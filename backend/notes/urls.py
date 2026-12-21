from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import (
    HealthCheckView, RegisterView, LoginView, LogoutView, MeView,
    ProfileView, notes_stats, global_search,
    NoteViewSet, CategoryViewSet,
    EducationLevelViewSet, SubjectViewSet, TopicViewSet, StudyNoteViewSet,
    BookmarkViewSet, ReadingProgressViewSet,
)

router = DefaultRouter()
router.register(r"notes", NoteViewSet, basename="notes")
router.register(r"categories", CategoryViewSet, basename="categories")
router.register(r"levels", EducationLevelViewSet, basename="levels")
router.register(r"subjects", SubjectViewSet, basename="subjects")
router.register(r"topics", TopicViewSet, basename="topics")
router.register(r"study-notes", StudyNoteViewSet, basename="study-notes")
router.register(r"bookmarks", BookmarkViewSet, basename="bookmarks")
router.register(r"progress", ReadingProgressViewSet, basename="progress")

urlpatterns = [
    path("health/", HealthCheckView.as_view()),
    path("auth/register/", RegisterView.as_view()),
    path("auth/login/", LoginView.as_view()),
    path("auth/logout/", LogoutView.as_view()),
    path("auth/me/", MeView.as_view()),
    path("profile/", ProfileView.as_view()),
    path("notes/stats/", notes_stats),
    path("search/", global_search),
    path("", include(router.urls)),
]