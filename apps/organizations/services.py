from django.db import transaction

from .models import PositionAssignment


@transaction.atomic
def set_primary_position(assignment: PositionAssignment):

    PositionAssignment.objects.filter(
        user=assignment.user,
        is_primary=True,
        is_active=True,
    ).update(is_primary=False)

    assignment.is_primary = True
    assignment.save(update_fields=["is_primary"])
