from apps.referrals.models import Referral, ReferralStatus


def get_position_inbox(position):
    """
    Referrals received by a position and still actionable.
    """

    return Referral.objects.filter(
        to_position=position,
        status__in=[
            ReferralStatus.PENDING,
            ReferralStatus.SEEN,
        ],
    ).select_related(
        "letter",
        "from_position",
        "from_position__department",
        "to_position",
        "to_position__department",
        "created_by_user",
    )


def get_position_pending(position):
    """
    Referrals received by a position and not seen yet.
    """

    return Referral.objects.filter(
        to_position=position,
        status=ReferralStatus.PENDING,
    ).select_related(
        "letter",
        "from_position",
        "from_position__department",
        "created_by_user",
    )


def get_position_seen(position):
    """
    Referrals received and seen, but not completed yet.
    """

    return Referral.objects.filter(
        to_position=position,
        status=ReferralStatus.SEEN,
    ).select_related(
        "letter",
        "from_position",
        "from_position__department",
        "created_by_user",
    )


def get_position_sent(position):
    """
    Referrals sent by a position.
    """

    return Referral.objects.filter(
        from_position=position,
    ).select_related(
        "letter",
        "from_position",
        "from_position__department",
        "to_position",
        "to_position__department",
        "created_by_user",
    )


def get_position_done(position):
    """
    Referrals completed by a position.
    """

    return Referral.objects.filter(
        to_position=position,
        status=ReferralStatus.DONE,
    ).select_related(
        "letter",
        "from_position",
        "from_position__department",
        "created_by_user",
    )


def get_position_returned_to_me(position):
    """
    Referrals that were sent by this position and returned by recipients.
    """

    return Referral.objects.filter(
        from_position=position,
        status=ReferralStatus.RETURNED,
    ).select_related(
        "letter",
        "from_position",
        "to_position",
        "to_position__department",
        "created_by_user",
    )
