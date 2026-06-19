from django.db import models
from django.utils import timezone

from apps.core.models import BaseModel
from apps.organizations.models import Position


class LetterStatus(models.TextChoices):
    DRAFT = "DRAFT", "پیش‌نویس"
    IN_REVIEW = "IN_REVIEW", "در حال بررسی"
    APPROVED = "APPROVED", "تأیید شده"
    SIGNED = "SIGNED", "امضا شده"
    NUMBERED = "NUMBERED", "شماره‌گذاری شده"
    SENT = "SENT", "ارسال شده"
    ARCHIVED = "ARCHIVED", "بایگانی شده"


class Letter(BaseModel):
    """
    Core letter entity.

    Architectural rule:
    The letter belongs to organizational positions, not directly to users.
    """

    subject = models.CharField(
        max_length=500,
        verbose_name="موضوع نامه",
    )
    body = models.TextField(
        verbose_name="متن نامه",
    )

    creator_position = models.ForeignKey(
        Position,
        on_delete=models.PROTECT,
        related_name="created_letters",
        verbose_name="سمت ایجادکننده",
    )
    sender_position = models.ForeignKey(
        Position,
        on_delete=models.PROTECT,
        related_name="sent_letters_as_sender",
        verbose_name="سمت فرستنده",
    )

    status = models.CharField(
        max_length=30,
        choices=LetterStatus.choices,
        default=LetterStatus.DRAFT,
        db_index=True,
        verbose_name="وضعیت",
    )

    letter_number = models.CharField(
        max_length=100,
        unique=True,
        null=True,
        blank=True,
        db_index=True,
        verbose_name="شماره نامه",
    )

    signed_at = models.DateTimeField(
        null=True,
        blank=True,
        verbose_name="زمان امضا",
    )
    numbered_at = models.DateTimeField(
        null=True,
        blank=True,
        verbose_name="زمان شماره‌گذاری",
    )
    sent_at = models.DateTimeField(
        null=True,
        blank=True,
        verbose_name="زمان ارسال",
    )
    archived_at = models.DateTimeField(
        null=True,
        blank=True,
        verbose_name="زمان بایگانی",
    )

    class Meta:
        verbose_name = "نامه"
        verbose_name_plural = "نامه‌ها"
        ordering = ["-created_at"]
        indexes = [
            models.Index(fields=["status"]),
            models.Index(fields=["letter_number"]),
            models.Index(fields=["creator_position", "status"]),
            models.Index(fields=["sender_position", "status"]),
            models.Index(fields=["created_at"]),
        ]

    def __str__(self):
        if self.letter_number:
            return f"{self.letter_number} - {self.subject}"
        return self.subject

    @property
    def is_draft(self):
        return self.status == LetterStatus.DRAFT

    @property
    def is_archived(self):
        return self.status == LetterStatus.ARCHIVED
