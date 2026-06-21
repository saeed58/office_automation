from django.db import models

from apps.core.models import BaseModel


class PositionPermissionCode(models.TextChoices):
    REFER_LETTER = "REFER_LETTER", "ارجاع نامه"
    VIEW_ALL_DEPARTMENT_LETTERS = "VIEW_ALL_DEPARTMENT_LETTERS", "مشاهده همه نامه های واحد"
    MANAGE_INCOMING_LETTERS = "MANAGE_INCOMING_LETTERS", "مدیریت نامه های وارده"
    MANAGE_OUTGOING_LETTERS = "MANAGE_OUTGOING_LETTERS", "مدیریت نامه های صادره"
    ARCHIVE_LETTER = "ARCHIVE_LETTER", "بایگانی نامه"
    NUMBER_LETTER = "NUMBER_LETTER", "شماره گذاری نامه"


class PositionPermission(BaseModel):
    position = models.ForeignKey(
        "organizations.Position",
        on_delete=models.CASCADE,
        related_name="position_permissions",
        verbose_name="سمت",
    )

    code = models.CharField(
        max_length=64,
        choices=PositionPermissionCode.choices,
        db_index=True,
        verbose_name="کد دسترسی",
    )

    is_active = models.BooleanField(
        default=True,
        verbose_name="فعال",
    )

    note = models.CharField(
        max_length=255,
        blank=True,
        verbose_name="توضیح",
    )

    class Meta:
        verbose_name = "دسترسی سمت"
        verbose_name_plural = "دسترسی های سمت"
        ordering = ["position", "code"]
        constraints = [
            models.UniqueConstraint(
                fields=["position", "code"],
                name="unique_position_permission_code",
            )
        ]
        indexes = [
            models.Index(fields=["position", "is_active"]),
            models.Index(fields=["code", "is_active"]),
        ]

    def __str__(self):
        return f"{self.position} - {self.code}"
