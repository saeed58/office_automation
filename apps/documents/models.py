import os
import uuid

from django.db import models

from apps.core.models import BaseModel
from apps.documents.validators import validate_document_file


def letter_document_upload_to(instance, filename):
    """
    Example:
    letters/2026/06/letter_12/doc_a1b2c3/file.pdf
    """

    ext = os.path.splitext(filename)[1].lower()
    safe_name = f"{uuid.uuid4().hex}{ext}"

    letter_id = instance.document.letter_id if instance.document_id else "unknown"

    return f"letters/{letter_id}/documents/{instance.document_id or 'new'}/{safe_name}"


class LetterDocumentType(models.TextChoices):
    MAIN = "MAIN", "فایل اصلی نامه"
    ATTACHMENT = "ATTACHMENT", "پیوست"
    SCAN = "SCAN", "اسکن"
    PDF_EXPORT = "PDF_EXPORT", "خروجی PDF"
    OTHER = "OTHER", "سایر"


class LetterDocument(BaseModel):
    """
    Logical document attached to a letter.
    Actual files are stored in LetterDocumentVersion.
    """

    letter = models.ForeignKey(
        "letters.Letter",
        on_delete=models.CASCADE,
        related_name="documents",
        verbose_name="نامه",
    )

    title = models.CharField(
        max_length=255,
        verbose_name="عنوان سند",
    )

    document_type = models.CharField(
        max_length=30,
        choices=LetterDocumentType.choices,
        default=LetterDocumentType.ATTACHMENT,
        db_index=True,
        verbose_name="نوع سند",
    )

    description = models.TextField(
        blank=True,
        verbose_name="توضیحات",
    )

    is_active = models.BooleanField(
        default=True,
        db_index=True,
        verbose_name="فعال است؟",
    )

    uploaded_by_user = models.ForeignKey(
        "accounts.User",
        on_delete=models.PROTECT,
        related_name="uploaded_letter_documents",
        verbose_name="بارگذاری‌شده توسط کاربر",
    )

    uploaded_by_position = models.ForeignKey(
        "organizations.Position",
        on_delete=models.PROTECT,
        related_name="uploaded_letter_documents",
        verbose_name="بارگذاری‌شده توسط سمت",
    )

    class Meta:
        verbose_name = "سند نامه"
        verbose_name_plural = "اسناد نامه"
        ordering = ["-created_at"]
        indexes = [
            models.Index(fields=["letter", "document_type"]),
            models.Index(fields=["letter", "is_active"]),
        ]

    def __str__(self):
        return f"{self.title} - {self.letter_id}"

    @property
    def latest_version(self):
        return self.versions.order_by("-version_number").first()


class LetterDocumentVersion(BaseModel):
    """
    Physical file version for a LetterDocument.
    """

    document = models.ForeignKey(
        LetterDocument,
        on_delete=models.CASCADE,
        related_name="versions",
        verbose_name="سند",
    )

    version_number = models.PositiveIntegerField(
        verbose_name="شماره نسخه",
    )

    file = models.FileField(
        upload_to=letter_document_upload_to,
        validators=[validate_document_file],
        verbose_name="فایل",
    )

    original_filename = models.CharField(
        max_length=255,
        verbose_name="نام اصلی فایل",
    )

    file_size = models.PositiveBigIntegerField(
        verbose_name="حجم فایل",
    )

    mime_type = models.CharField(
        max_length=120,
        blank=True,
        verbose_name="نوع MIME",
    )

    checksum_sha256 = models.CharField(
        max_length=64,
        blank=True,
        db_index=True,
        verbose_name="Checksum SHA256",
    )

    uploaded_by_user = models.ForeignKey(
        "accounts.User",
        on_delete=models.PROTECT,
        related_name="uploaded_letter_document_versions",
        verbose_name="بارگذاری نسخه توسط کاربر",
    )

    uploaded_by_position = models.ForeignKey(
        "organizations.Position",
        on_delete=models.PROTECT,
        related_name="uploaded_letter_document_versions",
        verbose_name="بارگذاری نسخه توسط سمت",
    )

    is_current = models.BooleanField(
        default=True,
        db_index=True,
        verbose_name="نسخه جاری؟",
    )

    class Meta:
        verbose_name = "نسخه سند نامه"
        verbose_name_plural = "نسخه‌های سند نامه"
        ordering = ["-version_number"]
        constraints = [
            models.UniqueConstraint(
                fields=["document", "version_number"],
                name="unique_letter_document_version_number",
            )
        ]
        indexes = [
            models.Index(fields=["document", "is_current"]),
            models.Index(fields=["checksum_sha256"]),
        ]

    def __str__(self):
        return f"{self.document_id} v{self.version_number}"
