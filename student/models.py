from django.db import models
from django.contrib.auth.models import User
from owner.models import Assignment, Question

class StudentSubmission(models.Model):
    student = models.ForeignKey(User, on_delete=models.CASCADE)
    assignment = models.ForeignKey(Assignment, on_delete=models.CASCADE)
    question = models.ForeignKey(Question, on_delete=models.CASCADE)
    code = models.TextField()
    output = models.TextField(blank=True, null=True)
    submitted_at = models.DateTimeField(auto_now_add=True)
    is_submitted = models.BooleanField(default=False)
    
    class Meta:
        unique_together = ['student', 'question']
    
    def __str__(self):
        return f"{self.student.username} - {self.question}"

class StudentScore(models.Model):
    student = models.ForeignKey(User, on_delete=models.CASCADE)
    assignment = models.ForeignKey(Assignment, on_delete=models.CASCADE)
    marks_obtained = models.FloatField(default=0)
    total_marks = models.FloatField(default=0)
    submitted_at = models.DateTimeField(auto_now_add=True)
    is_evaluated = models.BooleanField(default=False)
    
    class Meta:
        unique_together = ['student', 'assignment']
    
    def __str__(self):
        return f"{self.student.username} - {self.assignment.title}"