from apps.organizations.models import PositionAssignment
from apps.referrals.models import Referral


def get_user_active_positions(user):
    if user is None or not user.is_authenticated:
        return []

    return list(
        PositionAssignment.objects.filter(
            user=user,
            is_active=True,
        ).values_list("position_id", flat=True)
    )


def user_can_access_letter(user, letter) -> bool:
    """
    Central permission check for accessing a letter-related file.

    Access is granted if:
    - user is superuser
    - user is creator of the letter, if such field exists
    - user's active positions are involved in referrals of the letter
    """

    if user is None or not user.is_authenticated:
        return False

    if getattr(user, "is_superuser", False):
        return True

    active_position_ids = get_user_active_positions(user)

    if not active_position_ids:
        return False

    # Creator checks - compatible with different possible Letter model field names.
    creator_user_id = getattr(letter, "created_by_user_id", None)
    if creator_user_id and creator_user_id == user.id:
        return True

    creator_user_id = getattr(letter, "creator_user_id", None)
    if creator_user_id and creator_user_id == user.id:
        return True

    created_by_id = getattr(letter, "created_by_id", None)
    if created_by_id and created_by_id == user.id:
        return True

    # Creator position checks.
    creator_position_id = getattr(letter, "created_by_position_id", None)
    if creator_position_id and creator_position_id in active_position_ids:
        return True

    creator_position_id = getattr(letter, "creator_position_id", None)
    if creator_position_id and creator_position_id in active_position_ids:
        return True

    # Referral involvement checks.
    referral_exists = Referral.objects.filter(
        letter=letter,
    ).filter(
        # sender or receiver position is in user's active positions
        from_position_id__in=active_position_ids
    ).exists()

    if referral_exists:
        return True

    referral_exists = Referral.objects.filter(
        letter=letter,
        to_position_id__in=active_position_ids,
    ).exists()

    if referral_exists:
        return True

    return False


def user_can_access_document_version(user, version) -> bool:
    if version is None:
        return False

    if user is None or not user.is_authenticated:
        return False

    if getattr(user, "is_superuser", False):
        return True

    document = version.document

    if not document.is_active:
        return False

    if document.uploaded_by_user_id == user.id:
        return True

    if version.uploaded_by_user_id == user.id:
        return True

    return user_can_access_letter(user, document.letter)


def get_user_first_active_position(user):
    if user is None or not user.is_authenticated:
        return None

    assignment = (
        PositionAssignment.objects
        .filter(user=user, is_active=True)
        .select_related("position")
        .first()
    )

    return assignment.position if assignment else None


def get_request_active_position(request):
    position_id = request.session.get("active_position_id")

    if position_id:
        assignment = (
            PositionAssignment.objects
            .filter(
                user=request.user,
                position_id=position_id,
                is_active=True,
            )
            .select_related("position")
            .first()
        )

        if assignment:
            return assignment.position

    return get_user_first_active_position(request.user)


