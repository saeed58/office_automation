# apps/cartable/selectors.py

from django.db.models import Q

from apps.referrals.models import Referral, ReferralStatus
from apps.letters.models import Letter


def get_inbox_referrals(position):
    return (
        Referral.objects.select_related(
            "letter",
            "from_position",
            "to_position",
            "letter__creator_position",
            "letter__sender_position",
        )
        .filter(
            to_position=position,
            status__in=[
                ReferralStatus.PENDING,
                ReferralStatus.SEEN,
            ],
        )
        .order_by("-created_at")
    )


def get_pending_action_referrals(position):
    return get_inbox_referrals(position).filter(
        status=ReferralStatus.PENDING
    )


def get_sent_referrals(position):
    return (
        Referral.objects.select_related(
            "letter",
            "from_position",
            "to_position",
        )
        .filter(
            from_position=position,
        )
        .order_by("-created_at")
    )


def get_done_referrals(position):
    return (
        Referral.objects.select_related(
            "letter",
            "from_position",
            "to_position",
        )
        .filter(
            to_position=position,
            status=ReferralStatus.DONE,
        )
        .order_by("-acted_at")
    )


def get_returned_referrals(position):
    """
    Referrals that were returned to this position.
    """

    return (
        Referral.objects.select_related(
            "letter",
            "from_position",
            "to_position",
        )
        .filter(
            to_position=position,
            status=ReferralStatus.RETURNED,
        )
        .order_by("-acted_at")
    )


def get_letters_in_flow(position):
    return (
        Letter.objects.filter(
            Q(creator_position=position)
            | Q(sender_position=position)
            | Q(referrals__from_position=position)
            | Q(referrals__to_position=position)
        )
        .distinct()
        .order_by("-created_at")
    )
