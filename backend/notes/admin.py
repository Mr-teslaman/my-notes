from django.contrib import admin
from .models import (
    Category, Note, EducationLevel, Subject, Topic, StudyNote,
    RevisionQuestion, Bookmark, ReadingProgress, StudentProfile,
    StudyAttachment,
)

admin.site.register(Category)
admin.site.register(Note)
admin.site.register(EducationLevel)
admin.site.register(Subject)
admin.site.register(Topic)
admin.site.register(StudyNote)
admin.site.register(RevisionQuestion)
admin.site.register(Bookmark)
admin.site.register(ReadingProgress)
admin.site.register(StudentProfile)
admin.site.register(StudyAttachment)