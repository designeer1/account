from django import forms
from .models import StudentSubmission

class CodeSubmissionForm(forms.ModelForm):
    class Meta:
        model = StudentSubmission
        fields = ['code']
        widgets = {
            'code': forms.Textarea(attrs={'rows': 15, 'cols': 80, 'class': 'code-editor'}),
        }