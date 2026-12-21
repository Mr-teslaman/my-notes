from django.contrib.auth import authenticate
from django.contrib.auth.models import User
from django.db.models import Q

from rest_framework import status, viewsets
from rest_framework.authtoken.models import Token
from rest_framework.decorators import api_view, permission_classes, action
from rest_framework.parsers import MultiPartParser, FormParser
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework.parsers import JSONParser, MultiPartParser, FormParser

from .models import (
    Note, Category, EducationLevel, Subject, Topic, StudyNote,
    Bookmark, ReadingProgress, StudentProfile,
)
from .serializers import (
    RegisterSerializer, UserSerializer, NoteSerializer, CategorySerializer,
    EducationLevelSerializer, SubjectSerializer, TopicSerializer,
    StudyNoteSerializer, BookmarkSerializer, ReadingProgressSerializer,
    StudentProfileSerializer,
)


class HealthCheckView(APIView):
    permission_classes = [AllowAny]
    def get(self, request):
        return Response({"status": "ok", "service": "my-notes-api"})


class RegisterView(APIView):
    permission_classes = [AllowAny]
    def post(self, request):
        serializer = RegisterSerializer(data=request.data)
        if serializer.is_valid():
            user = serializer.save()
            token, _ = Token.objects.get_or_create(user=user)
            return Response(
                {"token": token.key, "user": UserSerializer(user).data},
                status=status.HTTP_201_CREATED,
            )
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class LoginView(APIView):
    permission_classes = [AllowAny]
    def post(self, request):
        user = authenticate(
            username=request.data.get("username"),
            password=request.data.get("password"),
        )
        if not user:
            return Response({"detail": "Invalid credentials"}, status=status.HTTP_401_UNAUTHORIZED)
        token, _ = Token.objects.get_or_create(user=user)
        return Response({"token": token.key, "user": UserSerializer(user).data})


class LogoutView(APIView):
    permission_classes = [IsAuthenticated]
    def post(self, request):
        request.user.auth_token.delete()
        return Response({"detail": "Logged out"})


class MeView(APIView):
    permission_classes = [IsAuthenticated]
    def get(self, request):
        return Response(UserSerializer(request.user).data)


class ProfileView(APIView):
    permission_classes = [IsAuthenticated]
    parser_classes = [MultiPartParser, FormParser, JSONParser]

    def get(self, request):
        profile, _ = StudentProfile.objects.get_or_create(user=request.user)
        return Response(StudentProfileSerializer(profile).data)

    def put(self, request):
        profile, _ = StudentProfile.objects.get_or_create(user=request.user)
        serializer = StudentProfileSerializer(profile, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            profile.refresh_from_db()
            if all([profile.school, profile.form, profile.guardian_phone]):
                profile.completed = True
                profile.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(["GET"])
@permission_classes([IsAuthenticated])
def notes_stats(request):
    qs = Note.objects.filter(user=request.user, is_trashed=False)
    return Response({
        "total": qs.count(),
        "pinned": qs.filter(is_pinned=True).count(),
        "favourites": qs.filter(is_favourite=True).count(),
        "archived": qs.filter(is_archived=True).count(),
    })


@api_view(["GET"])
@permission_classes([IsAuthenticated])
def global_search(request):
    q = request.query_params.get("q", "").strip()
    if not q:
        return Response({"subjects": [], "topics": [], "notes": []})
    subjects = Subject.objects.filter(name__icontains=q)[:10]
    topics = Topic.objects.filter(title__icontains=q).select_related("subject")[:10]
    notes = StudyNote.objects.filter(
        Q(title__icontains=q) | Q(content__icontains=q) | Q(introduction__icontains=q)
    ).select_related("topic", "topic__subject")[:10]
    return Response({
        "subjects": [{"id": s.id, "name": s.name, "icon": s.icon} for s in subjects],
        "topics": [{"id": t.id, "title": t.title, "subject": t.subject.name, "subject_id": t.subject_id} for t in topics],
        "notes": [
            {
                "id": n.id, "title": n.title,
                "topic_id": n.topic_id, "topic": n.topic.title,
                "subject": n.topic.subject.name, "subject_id": n.topic.subject_id,
            }
            for n in notes
        ],
    })


class NoteViewSet(viewsets.ModelViewSet):
    serializer_class = NoteSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        qs = Note.objects.filter(user=self.request.user)
        p = self.request.query_params
        if p.get("trash") == "true":
            qs = qs.filter(is_trashed=True)
        else:
            qs = qs.filter(is_trashed=False)
        if p.get("archived") == "true":
            qs = qs.filter(is_archived=True)
        if p.get("pinned") == "true":
            qs = qs.filter(is_pinned=True)
        if p.get("favourite") == "true":
            qs = qs.filter(is_favourite=True)
        if p.get("category"):
            qs = qs.filter(category_id=p.get("category"))
        if p.get("q"):
            qs = qs.filter(Q(title__icontains=p["q"]) | Q(content__icontains=p["q"]))
        return qs

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)

    @action(detail=True, methods=["post"])
    def toggle_pin(self, request, pk=None):
        note = self.get_object()
        note.is_pinned = not note.is_pinned
        note.save()
        return Response(NoteSerializer(note).data)

    @action(detail=True, methods=["post"])
    def toggle_favourite(self, request, pk=None):
        note = self.get_object()
        note.is_favourite = not note.is_favourite
        note.save()
        return Response(NoteSerializer(note).data)

    @action(detail=True, methods=["post"])
    def toggle_archive(self, request, pk=None):
        note = self.get_object()
        note.is_archived = not note.is_archived
        note.save()
        return Response(NoteSerializer(note).data)

    @action(detail=True, methods=["post"])
    def toggle_trash(self, request, pk=None):
        note = self.get_object()
        note.is_trashed = not note.is_trashed
        note.save()
        return Response(NoteSerializer(note).data)


class CategoryViewSet(viewsets.ModelViewSet):
    serializer_class = CategorySerializer
    permission_classes = [IsAuthenticated]
    def get_queryset(self):
        return Category.objects.filter(user=self.request.user)
    def perform_create(self, serializer):
        serializer.save(user=self.request.user)


class EducationLevelViewSet(viewsets.ReadOnlyModelViewSet):
    serializer_class = EducationLevelSerializer
    permission_classes = [IsAuthenticated]
    queryset = EducationLevel.objects.all()


class SubjectViewSet(viewsets.ReadOnlyModelViewSet):
    serializer_class = SubjectSerializer
    permission_classes = [IsAuthenticated]
    queryset = Subject.objects.all().prefetch_related("levels")


class TopicViewSet(viewsets.ReadOnlyModelViewSet):
    serializer_class = TopicSerializer
    permission_classes = [IsAuthenticated]
    queryset = Topic.objects.all()

    def get_queryset(self):
        qs = super().get_queryset()
        subject_id = self.request.query_params.get("subject")
        parent = self.request.query_params.get("parent")
        q = self.request.query_params.get("q")
        if subject_id:
            qs = qs.filter(subject_id=subject_id)
        if parent == "null":
            qs = qs.filter(parent__isnull=True)
        elif parent:
            qs = qs.filter(parent_id=parent)
        if q:
            qs = qs.filter(title__icontains=q)
        return qs


class StudyNoteViewSet(viewsets.ReadOnlyModelViewSet):
    serializer_class = StudyNoteSerializer
    permission_classes = [IsAuthenticated]
    queryset = StudyNote.objects.filter(is_published=True).select_related("topic")
    def get_queryset(self):
        qs = super().get_queryset()
        topic_id = self.request.query_params.get("topic")
        q = self.request.query_params.get("q")
        if topic_id:
            qs = qs.filter(topic_id=topic_id)
        if q:
            qs = qs.filter(Q(title__icontains=q) | Q(content__icontains=q))
        return qs


class BookmarkViewSet(viewsets.ModelViewSet):
    serializer_class = BookmarkSerializer
    permission_classes = [IsAuthenticated]
    def get_queryset(self):
        return Bookmark.objects.filter(user=self.request.user)
    def perform_create(self, serializer):
        serializer.save(user=self.request.user)


class ReadingProgressViewSet(viewsets.ModelViewSet):
    serializer_class = ReadingProgressSerializer
    permission_classes = [IsAuthenticated]
    def get_queryset(self):
        return ReadingProgress.objects.filter(user=self.request.user)
    def perform_create(self, serializer):
        serializer.save(user=self.request.user)