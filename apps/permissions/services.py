from django.core.exceptions import PermissionDenied

from apps.organizations.models import PositionAssignment
from apps.permissions.models import PositionPermissionCode
from apps.permissions.selectors import (
    get_latest_active_referral,
    is_last_active_recipient,
    is_position_in_letter_flow,
    is_secretariat_position,
    position_has_permission,
)
from apps.referrals.models import Referral, ReferralStatus


class LetterPermissionService:
    """
    Central policy layer for letter/referral actions.

    Main referral policy:
    - Secretariat positions can refer.
    - Positions with explicit REFER_LETTER permission can refer.
    - The latest active recipient of the letter can refer.
    """

    @staticmethod
    def ensure_user_has_position(*, user, position) -> None:
        if not user or not user.is_authenticated:
            raise PermissionDenied("Authentication required.")

        if not position or not position.is_active:
            raise PermissionDenied("Position is not active.")

        has_assignment = PositionAssignment.objects.filter(
            user=user,
            position=position,
            is_active=True,
            ended_at__isnull=True,
        ).exists()

        if not has_assignment:
            raise PermissionDenied(
                "User does not have an active assignment to this position."
            )

    @classmethod
    def can_view_letter(cls, *, letter, actor_position) -> bool:
        if not actor_position or not actor_position.is_active:
            return False

        if is_secretariat_position(actor_position):
            return True

        if position_has_permission(
            actor_position,
            PositionPermissionCode.MANAGE_INCOMING_LETTERS,
        ):
            return True

        if position_has_permission(
            actor_position,
            PositionPermissionCode.MANAGE_OUTGOING_LETTERS,
        ):
            return True

        if position_has_permission(
            actor_position,
            PositionPermissionCode.VIEW_ALL_DEPARTMENT_LETTERS,
        ):
            letter_department_ids = set()

            if letter.creator_position and letter.creator_position.department_id:
                letter_department_ids.add(letter.creator_position.department_id)

            if letter.sender_position and letter.sender_position.department_id:
                letter_department_ids.add(letter.sender_position.department_id)

            return actor_position.department_id in letter_department_ids

        if letter.creator_position_id == actor_position.id:
            return True

        if letter.sender_position_id == actor_position.id:
            return True

        return is_position_in_letter_flow(letter, actor_position)

    @classmethod
    def can_refer_letter(cls, *, letter, actor_position) -> bool:
        if not actor_position or not actor_position.is_active:
            return False

        if is_secretariat_position(actor_position):
            return True

        if position_has_permission(
            actor_position,
            PositionPermissionCode.REFER_LETTER,
        ):
            return True

        if is_last_active_recipient(letter, actor_position):
            return True

        return False

    @classmethod
    def can_act_on_referral(cls, *, referral, actor_position) -> bool:
        if not actor_position or not actor_position.is_active:
            return False

        return referral.to_position_id == actor_position.id

    @classmethod
    def can_cancel_referral(cls, *, referral, actor_position) -> bool:
        if not actor_position or not actor_position.is_active:
            return False

        if is_secretariat_position(actor_position):
            return True

        return referral.from_position_id == actor_position.id

    @classmethod
    def can_archive_letter(cls, *, letter, actor_position) -> bool:
        if not actor_position or not actor_position.is_active:
            return False

        if is_secretariat_position(actor_position):
            return True

        return position_has_permission(
            actor_position,
            PositionPermissionCode.ARCHIVE_LETTER,
        )

    @classmethod
    def can_number_letter(cls, *, letter, actor_position) -> bool:
        if not actor_position or not actor_position.is_active:
            return False

        if is_secretariat_position(actor_position):
            return True

        return position_has_permission(
            actor_position,
            PositionPermissionCode.NUMBER_LETTER,
        )

    @classmethod
    def can_complete_referral(cls, *, referral, actor_position) -> bool:
        if not cls.can_act_on_referral(
            referral=referral,
            actor_position=actor_position,
        ):
            return False

        return referral.status in {
            ReferralStatus.PENDING,
            ReferralStatus.SEEN,
        }

    @classmethod
    def can_return_referral(cls, *, referral, actor_position) -> bool:
        if not cls.can_act_on_referral(
            referral=referral,
            actor_position=actor_position,
        ):
            return False

        return referral.status in {
            ReferralStatus.PENDING,
            ReferralStatus.SEEN,
        }

    @classmethod
    def assert_can_view_letter(cls, *, letter, actor_user, actor_position) -> None:
        cls.ensure_user_has_position(
            user=actor_user,
            position=actor_position,
        )

        if not cls.can_view_letter(
            letter=letter,
            actor_position=actor_position,
        ):
            raise PermissionDenied("You do not have permission to view this letter.")

    @classmethod
    def assert_can_refer_letter(cls, *, letter, actor_user, actor_position) -> None:
        cls.ensure_user_has_position(
            user=actor_user,
            position=actor_position,
        )

        if not cls.can_refer_letter(
            letter=letter,
            actor_position=actor_position,
        ):
            raise PermissionDenied("You do not have permission to refer this letter.")

    @classmethod
    def assert_can_complete_referral(
        cls,
        *,
        referral,
        actor_user,
        actor_position,
    ) -> None:
        cls.ensure_user_has_position(
            user=actor_user,
            position=actor_position,
        )

        if not cls.can_complete_referral(
            referral=referral,
            actor_position=actor_position,
        ):
            raise PermissionDenied("You do not have permission to complete this referral.")

    @classmethod
    def assert_can_return_referral(
        cls,
        *,
        referral,
        actor_user,
        actor_position,
    ) -> None:
        cls.ensure_user_has_position(
            user=actor_user,
            position=actor_position,
        )

        if not cls.can_return_referral(
            referral=referral,
            actor_position=actor_position,
        ):
            raise PermissionDenied("You do not have permission to return this referral.")

    @classmethod
    def assert_can_cancel_referral(
        cls,
        *,
        referral,
        actor_user,
        actor_position,
    ) -> None:
        cls.ensure_user_has_position(
            user=actor_user,
            position=actor_position,
        )

        if not cls.can_cancel_referral(
            referral=referral,
            actor_position=actor_position,
        ):
            raise PermissionDenied("You do not have permission to cancel this referral.")

