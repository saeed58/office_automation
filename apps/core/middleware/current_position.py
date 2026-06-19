from apps.organizations.models import Position
from apps.organizations.models import PositionAssignment


class CurrentPositionMiddleware:
    """
    تعیین سمت فعال کاربر برای درخواست جاری.

    منبع اصلی:
    request.session["active_position_id"]

    اگر session خالی باشد، اولین سمت فعال کاربر انتخاب می‌شود.
    """

    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):

        request.current_position = None

        if request.user.is_authenticated:

            position_id = request.session.get("active_position_id")

            if position_id:
                try:
                    request.current_position = Position.objects.get(id=position_id)
                except Position.DoesNotExist:
                    request.session.pop("active_position_id", None)
                    request.current_position = None

            if request.current_position is None:
                assignment = (
                    PositionAssignment.objects
                    .filter(
                        user=request.user,
                        is_active=True,
                        ended_at__isnull=True,
                    )
                    .select_related("position")
                    .first()
                )

                if assignment:
                    request.current_position = assignment.position
                    request.session["active_position_id"] = str(assignment.position.id)

        response = self.get_response(request)
        return response
