from django.core.management.base import BaseCommand
from django.db import transaction
from notes.models import EducationLevel, Subject, Topic, StudyNote, RevisionQuestion

from .content import (
    mathematics, english, kiswahili, biology, chemistry, physics,
    geography, history, cre, business, agriculture, computer, home_science,
)

LEVELS = ["Form 1", "Form 2", "Form 3", "Form 4"]
SUBJECT_MODULES = [
    mathematics, english, kiswahili, biology, chemistry, physics,
    geography, history, cre, business, agriculture, computer, home_science,
]

class Command(BaseCommand):
    help = "Seed Kenyan secondary school study notes. Safe to re-run."

    @transaction.atomic
    def handle(self, *args, **options):
        levels = [
            EducationLevel.objects.get_or_create(name=n, defaults={"order": i})[0]
            for i, n in enumerate(LEVELS)
        ]
        for mod in SUBJECT_MODULES:
            data = mod.SUBJECT
            subj, _ = Subject.objects.update_or_create(
                name=data["name"],
                defaults={"icon": data["icon"], "description": data["description"]},
            )
            subj.levels.set(levels)
            for t in data["topics"]:
                topic, _ = Topic.objects.get_or_create(
                    subject=subj, title=t["title"], parent=None
                )
                for st in t["subtopics"]:
                    sub, _ = Topic.objects.get_or_create(
                        subject=subj, title=st["title"], parent=topic
                    )
                    for n in st["notes"]:
                        note, _ = StudyNote.objects.update_or_create(
                            topic=sub, title=n["title"],
                            defaults={
                                "introduction": n["introduction"],
                                "objectives": n["objectives"],
                                "content": n["content"],
                                "summary": n["summary"],
                                "is_published": True,
                            },
                        )
                        for i, (q, a) in enumerate(n["questions"]):
                            RevisionQuestion.objects.get_or_create(
                                study_note=note, question=q,
                                defaults={"answer": a, "order": i},
                            )
        self.stdout.write(self.style.SUCCESS("Seed complete."))