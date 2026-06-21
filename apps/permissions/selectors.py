from apps.permissions.models import PositionPermission, PositionPermissionCode
from apps.referrals.models import Referral, ReferralStatus


def get_position_permissions(position):
    return PositionPermission.objects.filter(
        position=position,
        is_active=True,
    )


def position_has_permission(position, code: str) -> bool:
    if not position or not position.is_active:
        return False

    return PositionPermission.objects.filter(
        position=position,
        code=code,
        is_active=True,
    ).exists()


def get_latest_active_referral(letter):
    return (
        Referral.objects.select_related(
            "from_position",
            "to_position",
            "parent_referral",
        )
        .filter(
            letter=letter,
            status__in=[
                ReferralStatus.PENDING,
                ReferralStatus.SEEN,
            ],
        )
        .order_by("-created_at")
        .first()
    )


def get_latest_referral(letter):
    return (
        Referral.objects.select_related(
            "from_position",
            "to_position",
            "parent_referral",
        )
        .filter(letter=letter)
        .order_by("-created_at")
        .first()
    )


def get_letter_positions(letter):
    position_ids = set()

    if letter.creator_position_id:
        position_ids.add(letter.creator_position_id)

    if letter.sender_position_id:
        position_ids.add(letter.sender_position_id)

    referral_pairs = Referral.objects.filter(letter=letter).values_list(
        "from_position_id",
        "to_position_id",
    )

    for from_position_id, to_position_id in referral_pairs:
        if from_position_id:
            position_ids.add(from_position_id)
        if to_position_id:
            position_ids.add(to_position_id)

    return position_ids


def is_position_in_letter_flow(letter, position) -> bool:
    if not position:
        return False

    return position.id in get_letter_positions(letter)


def is_last_active_recipient(letter, position) -> bool:
    latest_active_referral = get_latest_active_referral(letter)

    if not latest_active_referral:
        return False

    return latest_active_referral.to_position_id == position.id


def is_secretariat_position(position) -> bool:
    if not position or not position.is_active:
        return False

    if position.code:
        normalized_code = position.code.strip().upper()
        if normalized_code in {
            "SECRETARIAT",
            "OFFICE",
            "DAFTER",
            "DEBIRKHANEH",
        }:
            return True

    if position.title:
        normalized_title = position.title.strip().lower()
        secretariat_keywords = [
            "دبیرخانه",
            "دفتر",
            "secretariat",
            "office",
        ]
        return any(keyword in normalized_title for keyword in secretariat_keywords)

    return False
