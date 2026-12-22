from django.contrib.auth.models import User
from rest_framework import serializers

from .models import (
    Category, Note, EducationLevel, Subject, Topic, StudyNote,
    RevisionQuestion, Bookmark, ReadingProgress, StudentProfile,
    StudyAttachment,
)


class StudentProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = StudentProfile
        fields = (
            "id", "school", "form", "gender", "guardian_phone",
            "profile_picture", "completed",
        )


class RegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True, min_length=6)
    school = serializers.CharField(write_only=True, required=False, allow_blank=True)
    form = serializers.CharField(write_only=True, required=False, allow_blank=True)
    gender = serializers.CharField(write_only=True, required=False, allow_blank=True)
    guardian_phone = serializers.CharField(write_only=True, required=False, allow_blank=True)

    class Meta:
        model = User
        fields = (
            "id", "username", "email", "password",
            "school", "form", "gender", "guardian_phone",
        )

    def create(self, validated_data):
        profile_data = {
            "school": validated_data.pop("school", ""),
            "form": validated_data.pop("form", ""),
            "gender": validated_data.pop("gender", ""),
            "guardian_phone": validated_data.pop("guardian_phone", ""),
        }
        user = User.objects.create_user(
            username=validated_data["username"],
            email=validated_data.get("email", ""),
            password=validated_data["password"],
        )
        StudentProfile.objects.create(user=user, **profile_data)
        return user


class UserSerializer(serializers.ModelSerializer):
    student_profile = StudentProfileSerializer(read_only=True)

    class Meta:
        model = User
        fields = ("id", "username", "email", "student_profile")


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


class StudyAttachmentSerializer(serializers.ModelSerializer):
    file_url = serializers.SerializerMethodField()

    class Meta:
        model = StudyAttachment
        fields = ("id", "title", "file", "file_url", "uploaded_at")

    def get_file_url(self, obj):
        request = self.context.get("request")
        if request and obj.file:
            return request.build_absolute_uri(obj.file.url)
        return obj.file.url if obj.file else None


class StudyNoteSerializer(serializers.ModelSerializer):
    questions = RevisionQuestionSerializer(many=True, read_only=True)
    attachments = StudyAttachmentSerializer(many=True, read_only=True)

    class Meta:
        model = StudyNote
        fields = (
            "id", "topic", "title", "introduction", "objectives",
            "content", "summary", "is_published", "questions",
            "attachments", "created_at", "updated_at",
        )


class BookmarkSerializer(serializers.ModelSerializer):
    class Meta:
        model = Bookmark
        fields = ("id", "study_note", "created_at")


class ReadingProgressSerializer(serializers.ModelSerializer):
    class Meta:
        model = ReadingProgress
        fields = ("id", "topic", "completed", "updated_at")