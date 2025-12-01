from django.urls import path
from . import views

app_name = 'student'

urlpatterns = [
    path('', views.student_dashboard, name='student_dashboard'),
    path('dashboard/', views.student_dashboard, name='student_dashboard'),  # Alternative URL
    path('assignment/<int:assignment_id>/', views.take_assignment, name='take_assignment'),
    path('submit/<int:question_id>/', views.submit_code, name='submit_code'),
    path('submission/<int:submission_id>/', views.view_submission, name='view_submission'),
]