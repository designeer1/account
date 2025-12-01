from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import JsonResponse
from .models import Assignment, Question
from .forms import AssignmentForm, QuestionForm
from student.models import StudentSubmission, StudentScore
from django.core.mail import send_mail
from django.conf import settings

@login_required
def owner_dashboard(request):
    assignments = Assignment.objects.filter(created_by=request.user)
    return render(request, 'owner/dashboard.html', {'assignments': assignments})

@login_required
def create_assignment(request):
    if request.method == 'POST':
        form = AssignmentForm(request.POST)
        if form.is_valid():
            assignment = form.save(commit=False)
            assignment.created_by = request.user
            assignment.save()
            messages.success(request, 'Assignment created successfully! You can now add questions.')
            return redirect('owner:add_question', assignment_id=assignment.id)
    else:
        form = AssignmentForm()
    return render(request, 'owner/create_assignment.html', {'form': form})

@login_required
def add_question(request, assignment_id):
    assignment = get_object_or_404(Assignment, id=assignment_id, created_by=request.user)
    
    if request.method == 'POST':
        form = QuestionForm(request.POST)
        if form.is_valid():
            question = form.save(commit=False)
            question.assignment = assignment
            question.save()
            
            # Check if user wants to add more questions
            if 'add_another' in request.POST:
                messages.success(request, 'Question added successfully! Add another question.')
                return redirect('owner:add_question', assignment_id=assignment.id)
            else:
                messages.success(request, 'Question added successfully!')
                return redirect('owner:view_assignment', assignment_id=assignment.id)
    else:
        form = QuestionForm()
    
    # Get existing questions for this assignment
    existing_questions = assignment.questions.all()
    
    return render(request, 'owner/add_question.html', {
        'form': form,
        'assignment': assignment,
        'existing_questions': existing_questions
    })

@login_required
def edit_question(request, question_id):
    question = get_object_or_404(Question, id=question_id, assignment__created_by=request.user)
    
    if request.method == 'POST':
        form = QuestionForm(request.POST, instance=question)
        if form.is_valid():
            form.save()
            messages.success(request, 'Question updated successfully!')
            return redirect('owner:view_assignment', assignment_id=question.assignment.id)
    else:
        form = QuestionForm(instance=question)
    
    return render(request, 'owner/edit_question.html', {
        'form': form,
        'question': question,
        'assignment': question.assignment
    })

@login_required
def delete_question(request, question_id):
    question = get_object_or_404(Question, id=question_id, assignment__created_by=request.user)
    assignment_id = question.assignment.id
    question.delete()
    messages.success(request, 'Question deleted successfully!')
    return redirect('owner:view_assignment', assignment_id=assignment_id)

@login_required
def view_assignment(request, assignment_id):
    assignment = get_object_or_404(Assignment, id=assignment_id, created_by=request.user)
    questions = assignment.questions.all()
    
    return render(request, 'owner/view_assignment.html', {
        'assignment': assignment,
        'questions': questions
    })

@login_required
def publish_assignment(request, assignment_id):
    assignment = get_object_or_404(Assignment, id=assignment_id, created_by=request.user)
    
    if assignment.questions.count() == 0:
        messages.error(request, 'Cannot publish assignment without any questions!')
        return redirect('owner:view_assignment', assignment_id=assignment.id)
    
    assignment.is_published = True
    assignment.save()
    messages.success(request, 'Assignment published successfully! Students can now access it.')
    return redirect('owner:view_assignment', assignment_id=assignment.id)

@login_required
def student_reports(request, assignment_id):
    assignment = get_object_or_404(Assignment, id=assignment_id, created_by=request.user)
    submissions = StudentSubmission.objects.filter(assignment=assignment).select_related('student', 'question')
    scores = StudentScore.objects.filter(assignment=assignment)
    
    return render(request, 'owner/student_reports.html', {
        'assignment': assignment,
        'submissions': submissions,
        'scores': scores
    })

@login_required
def publish_marks(request, assignment_id):
    assignment = get_object_or_404(Assignment, id=assignment_id, created_by=request.user)
    
    if request.method == 'POST':
        scores = StudentScore.objects.filter(assignment=assignment, is_evaluated=True)
        
        for score in scores:
            # Send email to student
            subject = f'Marks for {assignment.title}'
            message = f'''
            Dear {score.student.username},
            
            Your marks for the assignment "{assignment.title}" have been published.
            
            Marks Obtained: {score.marks_obtained}
            Total Marks: {score.total_marks}
            
            Thank you for participating.
            '''
            
            send_mail(
                subject,
                message,
                settings.EMAIL_HOST_USER,
                [score.student.email],
                fail_silently=False,
            )
        
        assignment.is_published = True
        assignment.save()
        
        messages.success(request, 'Marks published and emails sent successfully!')
        return redirect('owner:student_reports', assignment_id=assignment.id)
    
    return redirect('owner:student_reports', assignment_id=assignment.id)