from django.conf import settings
from django.db import models
from django.utils import timezone

from apps.core.models import BaseModel


class Department(BaseModel):
    """
    Organizational department/unit.
    Example:
    - مدیریت مالی
    - منابع انسانی
    - دبیرخانه
    """

    title = models.CharField(
        max_length=255,
        verbose_name="عنوان واحد",
    )
    code = models.CharField(
        max_length=50,
        unique=True,
        verbose_name="کد واحد",
    )
    parent = models.ForeignKey(
        "self",
        null=True,
        blank=True,
        on_delete=models.PROTECT,
        related_name="children",
        verbose_name="واحد بالادستی",
    )
    is_active = models.BooleanField(
        default=True,
        verbose_name="فعال است؟",
    )

    class Meta:
        verbose_name = "واحد سازمانی"
        verbose_name_plural = "واحدهای سازمانی"
        ordering = ["title"]

    def __str__(self):
        return self.title


class Position(BaseModel):
    """
    Organizational position.

    Core architectural rule:
    Letters, referrals and actions are connected to Position, not directly to User.
    """

    department = models.ForeignKey(
        Department,
        on_delete=models.PROTECT,
        related_name="positions",
        verbose_name="واحد سازمانی",
    )
    title = models.CharField(
        max_length=255,
        verbose_name="عنوان سمت",
    )
    code = models.CharField(
        max_length=50,
        unique=True,
        verbose_name="کد سمت",
    )
    parent = models.ForeignKey(
        "self",
        null=True,
        blank=True,
        on_delete=models.PROTECT,
        related_name="children",
        verbose_name="سمت بالادستی",
    )
    is_active = models.BooleanField(
        default=True,
        verbose_name="فعال است؟",
    )

    class Meta:
        verbose_name = "سمت سازمانی"
        verbose_name_plural = "سمت‌های سازمانی"
        ordering = ["department__title", "title"]
        indexes = [
            models.Index(fields=["code"]),
            models.Index(fields=["is_active"]),
        ]

    def __str__(self):
        return f"{self.title} - {self.department}"


class PositionAssignment(BaseModel):
    """
    Connects a User to a Position.

    This model is historical.
    If a user leaves a position, we do NOT delete this record.
    We set ended_at and is_active=False.
    """

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.PROTECT,
        related_name="position_assignments",
        verbose_name="کاربر",
    )
    position = models.ForeignKey(
        Position,
        on_delete=models.PROTECT,
        related_name="assignments",
        verbose_name="سمت",
    )
    started_at = models.DateTimeField(
        default=timezone.now,
        verbose_name="تاریخ شروع",
    )
    ended_at = models.DateTimeField(
        null=True,
        blank=True,
        verbose_name="تاریخ پایان",
    )
    is_primary = models.BooleanField(
        default=False,
        verbose_name="سمت اصلی است؟",
    )
    is_active = models.BooleanField(
        default=True,
        db_index=True,
        verbose_name="فعال است؟",
    )

    class Meta:
        verbose_name = "انتصاب سمت"
        verbose_name_plural = "انتصاب‌های سمت"
        ordering = ["-started_at"]
        indexes = [
            models.Index(fields=["user", "is_active"]),
            models.Index(fields=["position", "is_active"]),
            models.Index(fields=["is_primary"]),
        ]

    def __str__(self):
        return f"{self.user} ← {self.position}"

    def close(self):
        """
        Ends this assignment without deleting the historical record.
        """

        self.ended_at = timezone.now()
        self.is_active = False
        self.save(update_fields=["ended_at", "is_active", "updated_at"])
