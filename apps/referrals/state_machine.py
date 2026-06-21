from django.core.exceptions import ValidationError

from apps.referrals.models import ReferralStatus


ALLOWED_REFERRAL_TRANSITIONS = {
    ReferralStatus.PENDING: {
        ReferralStatus.SEEN,
        ReferralStatus.DONE,
        ReferralStatus.RETURNED,
        ReferralStatus.CANCELLED,
    },
    ReferralStatus.SEEN: {
        ReferralStatus.DONE,
        ReferralStatus.RETURNED,
        ReferralStatus.CANCELLED,
    },
    ReferralStatus.DONE: set(),
    ReferralStatus.RETURNED: set(),
    ReferralStatus.CANCELLED: set(),
}


def can_transition(from_status: str, to_status: str) -> bool:
    return to_status in ALLOWED_REFERRAL_TRANSITIONS.get(from_status, set())


def validate_transition(from_status: str, to_status: str) -> None:
    if not can_transition(from_status, to_status):
        raise ValidationError(
            f"Invalid referral status transition: {from_status} -> {to_status}"
        )
