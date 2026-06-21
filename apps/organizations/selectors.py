from .models import PositionAssignment


def get_user_positions(user):

    return (
        PositionAssignment.objects
        .filter(
            user=user,
            is_active=True,
            ended_at__isnull=True,
        )
        .select_related(
            "position",
            "position__department",
        )
    )


def get_primary_position(user):

    assignment = (
        PositionAssignment.objects
        .filter(
            user=user,
            is_primary=True,
            is_active=True,
            ended_at__isnull=True,
        )
        .select_related("position")
        .first()
    )

    if assignment:
        return assignment.position

    return None
