from django.conf import settings
from django.db import models

from apps.core.models import BaseModel


class LetterActionType(models.TextChoices):

    CREATED = "CREATED", "ایجاد شد"
    
    APPROVED = "APPROVED", "تأیید شد"
    SIGNED = "SIGNED", "امضا شد"
    NUMBERED = "NUMBERED", "شماره‌گذاری شد"
    SENT = "SENT", "ارسال شد"
    ARCHIVED = "ARCHIVED", "بایگانی شد"

    REFERRED = "REFERRED", "ارجاع شد"
    REFERRAL_SEEN = "REFERRAL_SEEN", "ارجاع مشاهده شد"
    REFERRAL_DONE = "REFERRAL_DONE", "روی ارجاع اقدام شد"
    REFERRAL_RETURNED = "REFERRAL_RETURNED", "ارجاع برگشت داده شد"
    REFERRAL_CANCELLED = "REFERRAL_CANCELLED", "ارجاع لغو شد"

    STATUS_CHANGED = "STATUS_CHANGED", "تغییر وضعیت"
    NUMBER_ASSIGNED = "NUMBER_ASSIGNED", "شماره رسمی ثبت شد"
    
    UPDATED = "UPDATED", "ویرایش نامه"
    SUBMITTED_FOR_REVIEW = "SUBMITTED_FOR_REVIEW", "ارسال برای بررسی"
    
    
    
    
    
    
    
    RETURNED = "RETURNED", "بازگشت نامه"
    
    DOCUMENT_UPLOADED = "DOCUMENT_UPLOADED", "سند بارگذاری شد"
    DOCUMENT_VERSION_UPLOADED = "DOCUMENT_VERSION_UPLOADED", "نسخه جدید سند بارگذاری شد"
    DOCUMENT_DEACTIVATED = "DOCUMENT_DEACTIVATED", "سند غیرفعال شد"
    DOCUMENT_DOWNLOADED = "DOCUMENT_DOWNLOADED", "سند دانلود شد"


class LetterActionLog(BaseModel):
    """
    Immutable audit log for actions on letters.

    Important:
    This model records both the actual user and the organizational position
    used to perform the action.
    """

    letter = models.ForeignKey(
        "letters.Letter",
        on_delete=models.PROTECT,
        related_name="action_logs",
        verbose_name="نامه",
    )
    actor_user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.PROTECT,
        related_name="letter_action_logs",
        verbose_name="کاربر اقدام‌کننده",
    )
    actor_position = models.ForeignKey(
        "organizations.Position",
        on_delete=models.PROTECT,
        related_name="letter_action_logs",
        verbose_name="سمت اقدام‌کننده",
    )

    action_type = models.CharField(
        max_length=50,
        choices=LetterActionType.choices,
        db_index=True,
        verbose_name="نوع اقدام",
    )
    description = models.TextField(
        blank=True,
        verbose_name="توضیحات",
    )
    metadata = models.JSONField(
        default=dict,
        blank=True,
        verbose_name="داده تکمیلی",
    )

    class Meta:
        verbose_name = "لاگ اقدام نامه"
        verbose_name_plural = "لاگ اقدامات نامه"
        ordering = ["-created_at"]
        indexes = [
            models.Index(fields=["letter", "created_at"]),
            models.Index(fields=["actor_user", "created_at"]),
            models.Index(fields=["actor_position", "created_at"]),
            models.Index(fields=["action_type", "created_at"]),
        ]

    def __str__(self):
        return f"{self.letter} - {self.action_type} - {self.created_at}"
