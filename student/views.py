from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.utils import timezone
from django.http import JsonResponse
from owner.models import Assignment, Question
from student.models import StudentSubmission, StudentScore
from .forms import CodeSubmissionForm

@login_required
def student_dashboard(request):
    # Only show published assignments
    assignments = Assignment.objects.filter(is_published=True)
    student_scores = StudentScore.objects.filter(student=request.user)
    
    return render(request, 'student/student_dashboard.html', {
        'assignments': assignments,
        'student_scores': student_scores,
        'now': timezone.now()
    })

@login_required
def take_assignment(request, assignment_id):
    assignment = get_object_or_404(Assignment, id=assignment_id, is_published=True)
    
    # Check if assignment is active
    if not assignment.is_active():
        messages.error(request, 'This assignment is not currently active.')
        return redirect('student:student_dashboard')
    
    questions = assignment.questions.all()
    submissions = StudentSubmission.objects.filter(
        student=request.user, 
        assignment=assignment
    )
    
    return render(request, 'student/take_assignment.html', {
        'assignment': assignment,
        'questions': questions,
        'submissions': submissions
    })

@login_required
def submit_code(request, question_id):
    question = get_object_or_404(Question, id=question_id)
    assignment = question.assignment
    
    if not assignment.is_active():
        return JsonResponse({'error': 'Assignment is not active'})
    
    if request.method == 'POST':
        submission, created = StudentSubmission.objects.get_or_create(
            student=request.user,
            question=question,
            assignment=assignment
        )
        
        submission.code = request.POST.get('code', '')
        submission.is_submitted = True
        submission.save()
        
        return JsonResponse({'success': True})
    
    return JsonResponse({'error': 'Invalid request'})

@login_required
def view_submission(request, submission_id):
    submission = get_object_or_404(StudentSubmission, id=submission_id, student=request.user)
    return render(request, 'student/view_submission.html', {'submission': submission})