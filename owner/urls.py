from django.urls import path
from . import views

app_name = 'owner'

urlpatterns = [
    path('', views.owner_dashboard, name='dashboard'),
    path('create/', views.create_assignment, name='create_assignment'),
    path('assignment/<int:assignment_id>/', views.view_assignment, name='view_assignment'),
    path('assignment/<int:assignment_id>/add-question/', views.add_question, name='add_question'),
    path('question/<int:question_id>/edit/', views.edit_question, name='edit_question'),
    path('question/<int:question_id>/delete/', views.delete_question, name='delete_question'),
    path('assignment/<int:assignment_id>/publish/', views.publish_assignment, name='publish_assignment'),
    path('assignment/<int:assignment_id>/reports/', views.student_reports, name='student_reports'),
    path('assignment/<int:assignment_id>/publish-marks/', views.publish_marks, name='publish_marks'),
]