from apps.organizations.models import PositionAssignment


def get_user_positions(user):
    """
    Return active positions of a user.
    """

    return (
        PositionAssignment.objects
        .filter(
            user=user,
            is_active=True,
            ended_at__isnull=True,
        )
        .select_related("position")
    )


def user_has_position(user, position):
    """
    Check if user owns a position.
    """

    return PositionAssignment.objects.filter(
        user=user,
        position=position,
        is_active=True,
        ended_at__isnull=True,
    ).exists()
