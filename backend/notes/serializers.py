from django.contrib.auth.models import User
from rest_framework import serializers

from .models import (
    Category, Note, EducationLevel, Subject, Topic, StudyNote,
    RevisionQuestion, Bookmark, ReadingProgress,
)


class RegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True, min_length=6)

    class Meta:
        model = User
        fields = ("id", "username", "email", "password")

    def create(self, validated_data):
        return User.objects.create_user(
            username=validated_data["username"],
            email=validated_data.get("email", ""),
            password=validated_data["password"],
        )


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ("id", "username", "email")


class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ("id", "name", "color", "created_at")
        read_only_fields = ("id", "created_at")


class NoteSerializer(serializers.ModelSerializer):
    category_name = serializers.CharField(source="category.name", read_only=True, default=None)

    class Meta:
        model = Note
        fields = (
            "id", "title", "content", "category", "category_name", "color",
            "is_pinned", "is_favourite", "is_archived", "is_trashed",
            "created_at", "updated_at",
        )
        read_only_fields = ("id", "created_at", "updated_at")


class EducationLevelSerializer(serializers.ModelSerializer):
    class Meta:
        model = EducationLevel
        fields = ("id", "name", "order")


class TopicSerializer(serializers.ModelSerializer):
    class Meta:
        model = Topic
        fields = ("id", "subject", "parent", "title", "order")


class SubjectSerializer(serializers.ModelSerializer):
    levels = EducationLevelSerializer(many=True, read_only=True)

    class Meta:
        model = Subject
        fields = ("id", "name", "description", "icon", "cover_url", "levels")


class RevisionQuestionSerializer(serializers.ModelSerializer):
    class Meta:
        model = RevisionQuestion
        fields = ("id", "question", "answer", "order")


class StudyNoteSerializer(serializers.ModelSerializer):
    questions = RevisionQuestionSerializer(many=True, read_only=True)

    class Meta:
        model = StudyNote
        fields = (
            "id", "topic", "title", "introduction", "objectives",
            "content", "summary", "is_published", "questions",
            "created_at", "updated_at",
        )


class BookmarkSerializer(serializers.ModelSerializer):
    class Meta:
        model = Bookmark
        fields = ("id", "study_note", "created_at")


class ReadingProgressSerializer(serializers.ModelSerializer):
    class Meta:
        model = ReadingProgress
        fields = ("id", "topic", "completed", "updated_at")