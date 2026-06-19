from django.db.models import Q

from apps.referrals.models import Referral, ReferralStatus


def get_user_inbox(user):
    """
    All actionable referrals for user across all positions.
    """

    from apps.cartable.services import CartableService

    positions = CartableService.get_user_positions(user)

    return (
        Referral.objects.filter(
            to_position__in=positions,
            status__in=[
                ReferralStatus.PENDING,
                ReferralStatus.SEEN,
            ],
        )
        .select_related(
            "letter",
            "from_position",
            "from_position__department",
            "to_position",
            "to_position__department",
            "created_by_user",
        )
        .order_by("-created_at")
    )


def get_user_pending(user):
    """
    Referrals not yet seen.
    """

    from apps.cartable.services import CartableService

    positions = CartableService.get_user_positions(user)

    return (
        Referral.objects.filter(
            to_position__in=positions,
            status=ReferralStatus.PENDING,
        )
        .select_related(
            "letter",
            "from_position",
            "from_position__department",
        )
        .order_by("-created_at")
    )


def get_user_seen(user):
    """
    Seen but not acted.
    """

    from apps.cartable.services import CartableService

    positions = CartableService.get_user_positions(user)

    return (
        Referral.objects.filter(
            to_position__in=positions,
            status=ReferralStatus.SEEN,
        )
        .select_related(
            "letter",
            "from_position",
        )
        .order_by("-created_at")
    )


def get_user_sent(user):
    """
    Referrals sent by user positions.
    """

    from apps.cartable.services import CartableService

    positions = CartableService.get_user_positions(user)

    return (
        Referral.objects.filter(
            from_position__in=positions
        )
        .select_related(
            "letter",
            "to_position",
            "to_position__department",
        )
        .order_by("-created_at")
    )
