from django.db import models

from apps.core.models import BaseModel


class NumberingScope(models.TextChoices):
    GLOBAL = "GLOBAL", "سراسری"
    DEPARTMENT = "DEPARTMENT", "بر اساس واحد سازمانی"
    POSITION = "POSITION", "بر اساس سمت"


class NumberingResetPeriod(models.TextChoices):
    NEVER = "NEVER", "بدون ریست"
    YEARLY = "YEARLY", "سالانه"


class NumberingRule(BaseModel):
    """
    Defines how letter numbers should be generated.

    Example pattern:
        {year}/{department_code}/{sequence}
    """

    title = models.CharField(
        max_length=255,
        verbose_name="عنوان قانون",
    )

    code = models.CharField(
        max_length=100,
        unique=True,
        verbose_name="کد قانون",
    )

    scope = models.CharField(
        max_length=30,
        choices=NumberingScope.choices,
        default=NumberingScope.DEPARTMENT,
        verbose_name="دامنه شماره‌گذاری",
    )

    reset_period = models.CharField(
        max_length=30,
        choices=NumberingResetPeriod.choices,
        default=NumberingResetPeriod.YEARLY,
        verbose_name="دوره ریست",
    )

    pattern = models.CharField(
        max_length=255,
        default="{year}/{department_code}/{sequence}",
        verbose_name="الگوی شماره",
        help_text="Available variables: year, department_code, position_code, sequence",
    )

    sequence_padding = models.PositiveSmallIntegerField(
        default=6,
        verbose_name="تعداد رقم شماره ترتیبی",
    )

    is_active = models.BooleanField(
        default=True,
        db_index=True,
        verbose_name="فعال است؟",
    )

    class Meta:
        verbose_name = "قانون شماره‌گذاری"
        verbose_name_plural = "قوانین شماره‌گذاری"
        ordering = ["title"]

    def __str__(self):
        return f"{self.title} ({self.code})"


class NumberingSequence(BaseModel):
    """
    Stores the last used number for a specific rule/scope/year combination.
    This row must be locked with select_for_update during number generation.
    """

    rule = models.ForeignKey(
        NumberingRule,
        on_delete=models.PROTECT,
        related_name="sequences",
        verbose_name="قانون شماره‌گذاری",
    )

    year = models.PositiveIntegerField(
        null=True,
        blank=True,
        db_index=True,
        verbose_name="سال",
    )

    department = models.ForeignKey(
        "organizations.Department",
        null=True,
        blank=True,
        on_delete=models.PROTECT,
        related_name="numbering_sequences",
        verbose_name="واحد سازمانی",
    )

    position = models.ForeignKey(
        "organizations.Position",
        null=True,
        blank=True,
        on_delete=models.PROTECT,
        related_name="numbering_sequences",
        verbose_name="سمت",
    )

    last_number = models.PositiveIntegerField(
        default=0,
        verbose_name="آخرین شماره مصرف‌شده",
    )

    class Meta:
        verbose_name = "دنباله شماره‌گذاری"
        verbose_name_plural = "دنباله‌های شماره‌گذاری"
        constraints = [
            models.UniqueConstraint(
                fields=["rule", "year", "department", "position"],
                name="unique_numbering_sequence_scope",
            )
        ]
        indexes = [
            models.Index(fields=["rule", "year"]),
            models.Index(fields=["rule", "department"]),
            models.Index(fields=["rule", "position"]),
        ]

    def __str__(self):
        return (
            f"{self.rule.code} | year={self.year} | "
            f"dept={self.department_id} | pos={self.position_id} | "
            f"last={self.last_number}"
        )
