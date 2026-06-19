from apps.referrals.models import Referral
from apps.letters.models import Letter
from apps.referrals.models import ReferralStatus


def get_inbox_referrals(position):
    return (
        Referral.objects
        .filter(
            to_position=position,
            status=ReferralStatus.PENDING,
        )
        .select_related(
            "letter",
            "from_position",
            "from_position__department",
            "to_position",
            "to_position__department",
        )
        .order_by("-created_at")
    )


def get_sent_referrals(position):

    return (
        Referral.objects
        .filter(
            from_position=position
        )
        .select_related(
            "letter",
            "from_position",
            "to_position",
        )
        .order_by("-created_at")
    )


def get_returned_referrals(position):

    return (
        Referral.objects
        .filter(
            to_position=position,
            status=ReferralStatus.RETURNED,
        )
        .select_related(
            "letter",
            "from_position",
            "to_position",
        )
        .order_by("-created_at")
    )


def get_done_referrals(position):

    return (
        Referral.objects
        .filter(
            to_position=position,
            status=ReferralStatus.DONE,
        )
        .select_related(
            "letter",
            "from_position",
            "to_position",
        )
        .order_by("-created_at")
    )


def get_pending_referrals(position):

    return (
        Referral.objects
        .filter(
            to_position=position,
            status=ReferralStatus.PENDING,
        )
        .select_related(
            "letter",
            "from_position",
            "to_position",
        )
        .order_by("-created_at")
    )


def get_draft_letters(position):

    return (
        Letter.objects
        .filter(
            creator_position=position,
            status="DRAFT"
        )
        .order_by("-created_at")
    )
