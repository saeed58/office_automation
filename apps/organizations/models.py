from django.conf import settings
from django.db import models
from django.db.models import Q
from django.utils import timezone

from apps.core.models import BaseModel


class Department(BaseModel):
    """
    Organizational department / unit.
    """

    title = models.CharField(
        max_length=255,
        verbose_name="عنوان واحد",
    )

    code = models.CharField(
        max_length=50,
        unique=True,
        db_index=True,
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
        db_index=True,
        verbose_name="فعال است؟",
    )

    class Meta:
        verbose_name = "واحد سازمانی"
        verbose_name_plural = "واحدهای سازمانی"
        ordering = ["title"]
        indexes = [
            models.Index(fields=["code"]),
            models.Index(fields=["is_active"]),
        ]

    def __str__(self):
        return self.title


class Position(BaseModel):
    """
    Organizational position.

    Core rule:
    Letters and referrals belong to Positions, not Users.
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
        db_index=True,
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
        db_index=True,
        verbose_name="فعال است؟",
    )

    class Meta:
        verbose_name = "سمت سازمانی"
        verbose_name_plural = "سمت‌های سازمانی"
        ordering = ["department__title", "title"]
        indexes = [
            models.Index(fields=["code"]),
            models.Index(fields=["department"]),
            models.Index(fields=["is_active"]),
        ]

    def __str__(self):
        return f"{self.title} - {self.department}"


class PositionAssignment(BaseModel):
    """
    Connects a User to a Position.

    Historical model:
    assignments are never deleted.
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
        db_index=True,
        verbose_name="سمت اصلی است؟",
    )

    is_active = models.BooleanField(
        default=True,
        db_index=True,
        verbose_name="فعال است؟",
    )

    is_secretariat = models.BooleanField(
        default=False,
        db_index=True,
        verbose_name="سمت دبیرخانه",
    )
    

    class Meta:
        verbose_name = "انتصاب سمت"
        verbose_name_plural = "انتصاب‌های سمت"
        ordering = ["-started_at"]

        constraints = [

            models.UniqueConstraint(
                fields=["user", "position"],
                condition=Q(is_active=True),
                name="unique_active_user_position",
            ),

            models.UniqueConstraint(
                fields=["user"],
                condition=Q(is_primary=True, is_active=True),
                name="single_primary_position_per_user",
            ),
        ]

        indexes = [
            models.Index(fields=["user", "is_active"]),
            models.Index(fields=["position", "is_active"]),
            models.Index(fields=["is_primary"]),
        ]

    def __str__(self):
        return f"{self.user} ← {self.position}"

    def close(self):
        """
        End assignment while preserving history.
        """

        self.ended_at = timezone.now()
        self.is_active = False

        self.save(update_fields=[
            "ended_at",
            "is_active",
            "updated_at",
        ])
    def is_secretariat_position(position) -> bool:
        return bool(position and position.is_active and position.is_secretariat)