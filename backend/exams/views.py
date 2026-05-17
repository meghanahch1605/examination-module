from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import IsAuthenticated, AllowAny

from .models import Exam, Question, Submission
from .serializers import (
    RegisterSerializer,
    ExamSerializer,
    QuestionSerializer,
    QuestionCreateSerializer,
    SubmissionSerializer
)


class RegisterView(APIView):
    permission_classes = [AllowAny]

    def post(self, request):
        serializer = RegisterSerializer(data=request.data)

        if serializer.is_valid():
            serializer.save()
            return Response(
                {"message": "User registered successfully"},
                status=status.HTTP_201_CREATED
            )

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class ExamListCreateView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        exams = Exam.objects.all().order_by('-created_at')
        serializer = ExamSerializer(exams, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = ExamSerializer(data=request.data)

        if serializer.is_valid():
            serializer.save()
            return Response(
                {
                    "message": "Exam created successfully",
                    "data": serializer.data
                },
                status=status.HTTP_201_CREATED
            )

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class ExamDetailView(APIView):
    permission_classes = [IsAuthenticated]

    def get_object(self, exam_id):
        try:
            return Exam.objects.get(id=exam_id)
        except Exam.DoesNotExist:
            return None

    def get(self, request, exam_id):
        exam = self.get_object(exam_id)

        if exam is None:
            return Response(
                {"error": "Exam not found"},
                status=status.HTTP_404_NOT_FOUND
            )

        serializer = ExamSerializer(exam)
        return Response(serializer.data)

    def put(self, request, exam_id):
        exam = self.get_object(exam_id)

        if exam is None:
            return Response(
                {"error": "Exam not found"},
                status=status.HTTP_404_NOT_FOUND
            )

        serializer = ExamSerializer(exam, data=request.data)

        if serializer.is_valid():
            serializer.save()
            return Response(
                {
                    "message": "Exam updated successfully",
                    "data": serializer.data
                }
            )

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, exam_id):
        exam = self.get_object(exam_id)

        if exam is None:
            return Response(
                {"error": "Exam not found"},
                status=status.HTTP_404_NOT_FOUND
            )

        exam.delete()
        return Response({"message": "Exam deleted successfully"})


class QuestionListCreateView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request, exam_id):
        questions = Question.objects.filter(exam_id=exam_id)
        serializer = QuestionSerializer(questions, many=True)
        return Response(serializer.data)

    def post(self, request, exam_id):
        data = request.data.copy()
        data['exam'] = exam_id

        serializer = QuestionCreateSerializer(data=data)

        if serializer.is_valid():
            serializer.save()
            return Response(
                {
                    "message": "Question added successfully",
                    "data": serializer.data
                },
                status=status.HTTP_201_CREATED
            )

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class QuestionDetailView(APIView):
    permission_classes = [IsAuthenticated]

    def get_object(self, question_id):
        try:
            return Question.objects.get(id=question_id)
        except Question.DoesNotExist:
            return None

    def get(self, request, question_id):
        question = self.get_object(question_id)

        if question is None:
            return Response(
                {"error": "Question not found"},
                status=status.HTTP_404_NOT_FOUND
            )

        serializer = QuestionSerializer(question)
        return Response(serializer.data)

    def put(self, request, question_id):
        question = self.get_object(question_id)

        if question is None:
            return Response(
                {"error": "Question not found"},
                status=status.HTTP_404_NOT_FOUND
            )

        serializer = QuestionCreateSerializer(question, data=request.data)

        if serializer.is_valid():
            serializer.save()
            return Response(
                {
                    "message": "Question updated successfully",
                    "data": serializer.data
                }
            )

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, question_id):
        question = self.get_object(question_id)

        if question is None:
            return Response(
                {"error": "Question not found"},
                status=status.HTTP_404_NOT_FOUND
            )

        question.delete()
        return Response({"message": "Question deleted successfully"})


class SubmitExamView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request, exam_id):
        answers = request.data.get('answers', [])

        exam = Exam.objects.filter(id=exam_id).first()

        if exam is None:
            return Response(
                {"error": "Exam not found"},
                status=status.HTTP_404_NOT_FOUND
            )

        questions = Question.objects.filter(exam_id=exam_id)
        total_questions = questions.count()
        score = 0

        for question in questions:
            selected_answer = None

            for answer in answers:
                if int(answer.get('question_id')) == question.id:
                    selected_answer = answer.get('selected_answer')

            if selected_answer == question.correct_answer:
                score += 1

        submission = Submission.objects.create(
            user=request.user,
            exam=exam,
            score=score,
            total_questions=total_questions
        )

        return Response(
            {
                "message": "Exam submitted successfully",
                "submission_id": submission.id,
                "score": score,
                "total_questions": total_questions,
                "percentage": round((score / total_questions) * 100, 2) if total_questions > 0 else 0
            },
            status=status.HTTP_201_CREATED
        )


class ResultListView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        submissions = Submission.objects.filter(user=request.user).order_by('-submitted_at')
        serializer = SubmissionSerializer(submissions, many=True)
        return Response(serializer.data)