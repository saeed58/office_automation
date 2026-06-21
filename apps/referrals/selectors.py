from apps.referrals.models import Referral, ReferralStatus


def base_referral_queryset():
    return Referral.objects.select_related(
        "letter",
        "from_position",
        "from_position__department",
        "to_position",
        "to_position__department",
        "created_by_user",
        "parent_referral",
    )


def get_position_inbox(position):
    """
    Actionable referrals received by a position.
    """

    return base_referral_queryset().filter(
        to_position=position,
        status__in=[
            ReferralStatus.PENDING,
            ReferralStatus.SEEN,
        ],
    )


def get_position_pending(position):
    return base_referral_queryset().filter(
        to_position=position,
        status=ReferralStatus.PENDING,
    )


def get_position_seen(position):
    return base_referral_queryset().filter(
        to_position=position,
        status=ReferralStatus.SEEN,
    )


def get_position_sent(position):
    return base_referral_queryset().filter(
        from_position=position,
    )


def get_position_done(position):
    return base_referral_queryset().filter(
        to_position=position,
        status=ReferralStatus.DONE,
    )


def get_position_returned_to_me(position):
    return base_referral_queryset().filter(
        from_position=position,
        status=ReferralStatus.RETURNED,
    )


def get_letter_referral_chain(letter):
    """
    Full referral history of one letter.
    """

    return base_referral_queryset().filter(
        letter=letter,
    ).order_by("created_at")


def get_referral_children(referral):
    return base_referral_queryset().filter(
        parent_referral=referral,
    ).order_by("created_at")


def count_position_unseen_referrals(position):
    return Referral.objects.filter(
        to_position=position,
        status=ReferralStatus.PENDING,
    ).count()
