from apps.organizations.models import PositionAssignment


class CartableService:
    """
    Utility service for cartable operations.
    """

    @staticmethod
    def get_user_positions(user):
        """
        Returns active positions of a user.
        """

        assignments = (
            PositionAssignment.objects
            .filter(user=user, is_active=True)
            .select_related("position", "position__department")
        )

        return [a.position for a in assignments]
