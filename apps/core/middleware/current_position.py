from apps.organizations.models import Position
from apps.organizations.models import PositionAssignment


class CurrentPositionMiddleware:
    """
    Resolve active position for each request.

    Priority:
    1) session["active_position_id"]
    2) first active assignment

    Result stored at:
        request.current_position
    """

    SESSION_KEY = "active_position_id"

    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):

        request.current_position = None

        if request.user.is_authenticated:

            position = self._resolve_from_session(request)

            if not position:
                position = self._resolve_from_assignment(request)

            request.current_position = position

        return self.get_response(request)

    def _resolve_from_session(self, request):
        position_id = request.session.get(self.SESSION_KEY)

        if not position_id:
            return None

        try:
            position = Position.objects.get(id=position_id)

            valid = PositionAssignment.objects.filter(
                user=request.user,
                position=position,
                is_active=True,
                ended_at__isnull=True,
            ).exists()

            if valid:
                return position

        except Position.DoesNotExist:
            pass

        request.session.pop(self.SESSION_KEY, None)
        return None

    def _resolve_from_assignment(self, request):

        assignment = (
            PositionAssignment.objects
            .filter(
                user=request.user,
                is_active=True,
                ended_at__isnull=True,
            )
            .select_related("position")
            .order_by("created_at")
            .first()
        )

        if not assignment:
            return None

        request.session[self.SESSION_KEY] = str(assignment.position.id)

        return assignment.position