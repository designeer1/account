from django.contrib import admin
from .models import Assignment, Question

@admin.register(Assignment)
class AssignmentAdmin(admin.ModelAdmin):
    list_display = ['title', 'created_by', 'start_time', 'end_time', 'is_published', 'questions_count']
    list_filter = ['is_published', 'start_time', 'end_time', 'created_by']
    search_fields = ['title', 'description']
    
    def questions_count(self, obj):
        return obj.questions.count()
    questions_count.short_description = 'Questions'

@admin.register(Question)
class QuestionAdmin(admin.ModelAdmin):
    list_display = ['assignment', 'question_type', 'max_marks', 'order']
    list_filter = ['question_type', 'assignment']
    search_fields = ['question_text', 'assignment__title']