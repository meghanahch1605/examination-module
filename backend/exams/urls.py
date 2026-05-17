from django.urls import path
from .views import (
    RegisterView,
    ExamListCreateView,
    ExamDetailView,
    QuestionListCreateView,
    QuestionDetailView,
    SubmitExamView,
    ResultListView
)

urlpatterns = [
    path('register/', RegisterView.as_view(), name='register'),

    path('exams/', ExamListCreateView.as_view(), name='exam-list-create'),
    path('exams/<int:exam_id>/', ExamDetailView.as_view(), name='exam-detail'),

    path('exams/<int:exam_id>/questions/', QuestionListCreateView.as_view(), name='question-list-create'),
    path('questions/<int:question_id>/', QuestionDetailView.as_view(), name='question-detail'),

    path('exams/<int:exam_id>/submit/', SubmitExamView.as_view(), name='submit-exam'),

    path('results/', ResultListView.as_view(), name='results'),
]