from django.conf import settings
from django.db import models
from django.db.models import Q
from django.utils import timezone

from apps.core.models import BaseModel


class ReferralStatus(models.TextChoices):
    PENDING = "PENDING", "در انتظار مشاهده"
    SEEN = "SEEN", "مشاهده شده"
    DONE = "DONE", "اقدام شده"
    RETURNED = "RETURNED", "برگشت داده شده"
    CANCELLED = "CANCELLED", "لغو شده"


class Referral(BaseModel):
    """
    Represents routing/referral of a letter from one organizational position
    to another organizational position.

    Architectural rule:
    Referral ownership is position-based, not user-based.
    """

    letter = models.ForeignKey(
        "letters.Letter",
        on_delete=models.PROTECT,
        related_name="referrals",
        verbose_name="نامه",
    )

    from_position = models.ForeignKey(
        "organizations.Position",
        on_delete=models.PROTECT,
        related_name="outgoing_referrals",
        verbose_name="از سمت",
    )

    to_position = models.ForeignKey(
        "organizations.Position",
        on_delete=models.PROTECT,
        related_name="incoming_referrals",
        verbose_name="به سمت",
    )

    created_by_user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.PROTECT,
        related_name="created_referrals",
        verbose_name="کاربر ایجادکننده ارجاع",
    )

    parent_referral = models.ForeignKey(
        "self",
        null=True,
        blank=True,
        on_delete=models.PROTECT,
        related_name="child_referrals",
        verbose_name="ارجاع والد",
    )

    status = models.CharField(
        max_length=30,
        choices=ReferralStatus.choices,
        default=ReferralStatus.PENDING,
        db_index=True,
        verbose_name="وضعیت ارجاع",
    )

    note = models.TextField(
        blank=True,
        verbose_name="توضیحات ارجاع",
    )

    response_note = models.TextField(
        blank=True,
        verbose_name="توضیحات پاسخ/اقدام",
    )

    seen_at = models.DateTimeField(
        null=True,
        blank=True,
        verbose_name="زمان مشاهده",
    )

    acted_at = models.DateTimeField(
        null=True,
        blank=True,
        verbose_name="زمان اقدام",
    )

    class Meta:
        verbose_name = "ارجاع"
        verbose_name_plural = "ارجاع‌ها"
        ordering = ["-created_at"]

        indexes = [
            models.Index(fields=["letter", "created_at"]),
            models.Index(fields=["from_position", "created_at"]),
            models.Index(fields=["to_position", "created_at"]),
            models.Index(fields=["to_position", "status"]),
            models.Index(fields=["from_position", "status"]),
            models.Index(fields=["status", "created_at"]),
            models.Index(fields=["parent_referral"]),
        ]

        constraints = [
            models.CheckConstraint(
                condition=~Q(from_position=models.F("to_position")),
                name="referral_from_and_to_positions_must_differ",
            ),
        ]

    def __str__(self):
        return f"{self.letter} | {self.from_position} -> {self.to_position}"

    @property
    def is_pending(self):
        return self.status == ReferralStatus.PENDING

    @property
    def is_seen(self):
        return self.status == ReferralStatus.SEEN

    @property
    def is_done(self):
        return self.status == ReferralStatus.DONE

    @property
    def is_returned(self):
        return self.status == ReferralStatus.RETURNED

    @property
    def is_cancelled(self):
        return self.status == ReferralStatus.CANCELLED

    @property
    def is_actionable(self):
        return self.status in {
            ReferralStatus.PENDING,
            ReferralStatus.SEEN,
        }

    @property
    def is_closed(self):
        return self.status in {
            ReferralStatus.DONE,
            ReferralStatus.RETURNED,
            ReferralStatus.CANCELLED,
        }
