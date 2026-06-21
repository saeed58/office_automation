from django.db import models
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
    )

    letter_number = models.CharField(
        max_length=100,
        unique=True,
        null=True,
        blank=True,
        db_index=True,
    )

    signed_at = models.DateTimeField(null=True, blank=True)
    numbered_at = models.DateTimeField(null=True, blank=True)
    sent_at = models.DateTimeField(null=True, blank=True)
    archived_at = models.DateTimeField(null=True, blank=True)

    class Meta:
        ordering = ["-created_at"]

        indexes = [
            models.Index(fields=["status"]),
            models.Index(fields=["letter_number"]),
            models.Index(fields=["creator_position", "status"]),
            models.Index(fields=["sender_position", "status"]),
        ]

    def __str__(self):

        if self.letter_number:
            return f"{self.letter_number} - {self.subject}"

        return self.subject
