from django.core.exceptions import PermissionDenied, ValidationError
from django.db import transaction
from django.utils import timezone

from apps.audit.models import LetterActionLog, LetterActionType
from apps.organizations.models import Position, PositionAssignment
from apps.referrals.models import Referral, ReferralStatus


class ReferralService:
    """
    Service layer for letter referrals.

    Rules:
    - Referrals are position-based.
    - The actor user must have an active assignment to actor_position.
    - Business operations must go through this service.
    """

    @staticmethod
    def _ensure_position_is_active(position: Position) -> None:
        if not position.is_active:
            raise PermissionDenied("Position is not active.")

    @staticmethod
    def _ensure_user_has_position(*, user, position: Position) -> None:
        exists = PositionAssignment.objects.filter(
            user=user,
            position=position,
            is_active=True,
        ).exists()

        if not exists:
            raise PermissionDenied(
                "User does not have an active assignment to this position."
            )

    @staticmethod
    def _log_action(
        *,
        letter,
        actor_user,
        actor_position: Position,
        action_type: str,
        description: str = "",
        metadata: dict | None = None,
    ) -> LetterActionLog:
        return LetterActionLog.objects.create(
            letter=letter,
            actor_user=actor_user,
            actor_position=actor_position,
            action_type=action_type,
            description=description,
            metadata=metadata or {},
        )

    @classmethod
    @transaction.atomic
    def refer_letter(
        cls,
        *,
        letter,
        from_position: Position,
        to_position: Position,
        actor_user,
        note: str = "",
        parent_referral: Referral | None = None,
    ) -> Referral:
        """
        Refers a letter from one position to another position.
        """

        cls._ensure_position_is_active(from_position)
        cls._ensure_position_is_active(to_position)
        cls._ensure_user_has_position(
            user=actor_user,
            position=from_position,
        )

        if from_position.id == to_position.id:
            raise ValidationError(
                "Cannot refer a letter to the same position."
            )

        referral = Referral.objects.create(
            letter=letter,
            from_position=from_position,
            to_position=to_position,
            created_by_user=actor_user,
            parent_referral=parent_referral,
            status=ReferralStatus.PENDING,
            note=note,
        )

        cls._log_action(
            letter=letter,
            actor_user=actor_user,
            actor_position=from_position,
            action_type=LetterActionType.REFERRED,
            description="نامه ارجاع شد.",
            metadata={
                "referral_id": str(referral.id),
                "from_position_id": str(from_position.id),
                "to_position_id": str(to_position.id),
                "note": note,
            },
        )

        return referral

    @classmethod
    @transaction.atomic
    def mark_as_seen(
        cls,
        *,
        referral: Referral,
        actor_user,
        actor_position: Position,
    ) -> Referral:
        """
        Marks a referral as seen by the recipient position.
        """

        referral = Referral.objects.select_for_update().get(id=referral.id)

        cls._ensure_position_is_active(actor_position)
        cls._ensure_user_has_position(
            user=actor_user,
            position=actor_position,
        )

        if referral.to_position_id != actor_position.id:
            raise PermissionDenied(
                "Only the recipient position can mark this referral as seen."
            )

        if referral.status == ReferralStatus.PENDING:
            referral.status = ReferralStatus.SEEN
            referral.seen_at = timezone.now()
            referral.save(update_fields=["status", "seen_at", "updated_at"])

        return referral

    @classmethod
    @transaction.atomic
    def complete_referral(
        cls,
        *,
        referral: Referral,
        actor_user,
        actor_position: Position,
        response_note: str = "",
    ) -> Referral:
        """
        Marks a referral as done/action taken.
        """

        referral = Referral.objects.select_for_update().get(id=referral.id)

        cls._ensure_position_is_active(actor_position)
        cls._ensure_user_has_position(
            user=actor_user,
            position=actor_position,
        )

        if referral.to_position_id != actor_position.id:
            raise PermissionDenied(
                "Only the recipient position can complete this referral."
            )

        if referral.status not in [
            ReferralStatus.PENDING,
            ReferralStatus.SEEN,
        ]:
            raise ValidationError(
                f"Referral cannot be completed from status {referral.status}."
            )

        referral.status = ReferralStatus.DONE
        referral.response_note = response_note
        referral.acted_at = timezone.now()
        referral.save(
            update_fields=[
                "status",
                "response_note",
                "acted_at",
                "updated_at",
            ]
        )

        cls._log_action(
            letter=referral.letter,
            actor_user=actor_user,
            actor_position=actor_position,
            action_type=LetterActionType.STATUS_CHANGED,
            description="روی ارجاع نامه اقدام شد.",
            metadata={
                "referral_id": str(referral.id),
                "referral_status": ReferralStatus.DONE,
                "response_note": response_note,
            },
        )

        return referral

    @classmethod
    @transaction.atomic
    def return_referral(
        cls,
        *,
        referral: Referral,
        actor_user,
        actor_position: Position,
        response_note: str = "",
    ) -> Referral:
        """
        Returns a referral back to the sender position.
        """

        referral = Referral.objects.select_for_update().get(id=referral.id)

        cls._ensure_position_is_active(actor_position)
        cls._ensure_user_has_position(
            user=actor_user,
            position=actor_position,
        )

        if referral.to_position_id != actor_position.id:
            raise PermissionDenied(
                "Only the recipient position can return this referral."
            )

        if referral.status not in [
            ReferralStatus.PENDING,
            ReferralStatus.SEEN,
        ]:
            raise ValidationError(
                f"Referral cannot be returned from status {referral.status}."
            )

        referral.status = ReferralStatus.RETURNED
        referral.response_note = response_note
        referral.acted_at = timezone.now()
        referral.save(
            update_fields=[
                "status",
                "response_note",
                "acted_at",
                "updated_at",
            ]
        )

        cls._log_action(
            letter=referral.letter,
            actor_user=actor_user,
            actor_position=actor_position,
            action_type=LetterActionType.RETURNED,
            description="ارجاع نامه برگشت داده شد.",
            metadata={
                "referral_id": str(referral.id),
                "from_position_id": str(referral.to_position_id),
                "returned_to_position_id": str(referral.from_position_id),
                "response_note": response_note,
            },
        )

        return referral

    @classmethod
    @transaction.atomic
    def cancel_referral(
        cls,
        *,
        referral: Referral,
        actor_user,
        actor_position: Position,
        reason: str = "",
    ) -> Referral:
        """
        Cancels a referral by the sender position.

        Usually allowed only while the referral is not acted upon.
        """

        referral = Referral.objects.select_for_update().get(id=referral.id)

        cls._ensure_position_is_active(actor_position)
        cls._ensure_user_has_position(
            user=actor_user,
            position=actor_position,
        )

        if referral.from_position_id != actor_position.id:
            raise PermissionDenied(
                "Only the sender position can cancel this referral."
            )

        if referral.status not in [
            ReferralStatus.PENDING,
            ReferralStatus.SEEN,
        ]:
            raise ValidationError(
                f"Referral cannot be cancelled from status {referral.status}."
            )

        referral.status = ReferralStatus.CANCELLED
        referral.acted_at = timezone.now()
        referral.response_note = reason
        referral.save(
            update_fields=[
                "status",
                "acted_at",
                "response_note",
                "updated_at",
            ]
        )

        cls._log_action(
            letter=referral.letter,
            actor_user=actor_user,
            actor_position=actor_position,
            action_type=LetterActionType.STATUS_CHANGED,
            description="ارجاع نامه لغو شد.",
            metadata={
                "referral_id": str(referral.id),
                "referral_status": ReferralStatus.CANCELLED,
                "reason": reason,
            },
        )

        return referral
