from django.db import models

class CodeExecutionResult(models.Model):
    submission = models.OneToOneField('student.StudentSubmission', on_delete=models.CASCADE)
    execution_time = models.FloatField(null=True, blank=True)
    memory_used = models.FloatField(null=True, blank=True)
    status = models.CharField(max_length=20)  # success, error, timeout
    created_at = models.DateTimeField(auto_now_add=True)