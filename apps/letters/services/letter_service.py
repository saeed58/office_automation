from django.core.exceptions import PermissionDenied
from django.db import transaction
from django.utils import timezone

from apps.audit.models import LetterActionLog, LetterActionType
from apps.letters.models import Letter, LetterStatus
from apps.letters.state_machine import validate_transition
from apps.organizations.models import Position

from django.core.exceptions import ValidationError
from django.db import transaction

from apps.numbering.services import NumberingService
from apps.audit.models import LetterActionLog, LetterActionType


class LetterService:
    """
    Service layer for letter business operations.

    Rule:
    Views, admin actions and API endpoints must call this service instead of
    directly changing letter status or important fields.
    """

    @staticmethod
    def _log_action(
        *,
        letter: Letter,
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

    @staticmethod
    def _ensure_position_is_active(actor_position: Position) -> None:
        if not actor_position.is_active:
            raise PermissionDenied("Actor position is not active.")

    @staticmethod
    def _change_status(
        *,
        letter: Letter,
        to_status: str,
    ) -> None:
        validate_transition(letter.status, to_status)
        letter.status = to_status

    @classmethod
    @transaction.atomic
    def create_letter(
        cls,
        *,
        subject: str,
        body: str,
        creator_position: Position,
        sender_position: Position,
        actor_user,
    ) -> Letter:
        """
        Creates a draft letter.

        The letter is position-owned. actor_user is only logged as the real
        operator who performed the action.
        """

        cls._ensure_position_is_active(creator_position)
        cls._ensure_position_is_active(sender_position)

        letter = Letter.objects.create(
            subject=subject,
            body=body,
            creator_position=creator_position,
            sender_position=sender_position,
            status=LetterStatus.DRAFT,
        )

        cls._log_action(
            letter=letter,
            actor_user=actor_user,
            actor_position=creator_position,
            action_type=LetterActionType.CREATED,
            description="نامه ایجاد شد.",
            metadata={
                "subject": subject,
                "creator_position_id": str(creator_position.id),
                "sender_position_id": str(sender_position.id),
            },
        )

        return letter

    @classmethod
    @transaction.atomic
    def submit_for_review(
        cls,
        *,
        letter: Letter,
        actor_user,
        actor_position: Position,
    ) -> Letter:
        """
        Moves a draft letter to IN_REVIEW.
        """

        cls._ensure_position_is_active(actor_position)

        if letter.creator_position_id != actor_position.id:
            raise PermissionDenied(
                "Only the creator position can submit this letter for review."
            )

        cls._change_status(
            letter=letter,
            to_status=LetterStatus.IN_REVIEW,
        )
        letter.save(update_fields=["status", "updated_at"])

        cls._log_action(
            letter=letter,
            actor_user=actor_user,
            actor_position=actor_position,
            action_type=LetterActionType.SUBMITTED_FOR_REVIEW,
            description="نامه برای بررسی ارسال شد.",
            metadata={
                "from_status": LetterStatus.DRAFT,
                "to_status": LetterStatus.IN_REVIEW,
            },
        )

        return letter

    @classmethod
    @transaction.atomic
    def approve_letter(
        cls,
        *,
        letter: Letter,
        actor_user,
        actor_position: Position,
    ) -> Letter:
        """
        Moves a letter from IN_REVIEW to APPROVED.
        """

        cls._ensure_position_is_active(actor_position)

        if letter.sender_position_id != actor_position.id:
            raise PermissionDenied(
                "Only the sender position can approve this letter."
            )

        cls._change_status(
            letter=letter,
            to_status=LetterStatus.APPROVED,
        )
        letter.save(update_fields=["status", "updated_at"])

        cls._log_action(
            letter=letter,
            actor_user=actor_user,
            actor_position=actor_position,
            action_type=LetterActionType.APPROVED,
            description="نامه تأیید شد.",
            metadata={
                "from_status": LetterStatus.IN_REVIEW,
                "to_status": LetterStatus.APPROVED,
            },
        )

        return letter

    @classmethod
    @transaction.atomic
    def sign_letter(
        cls,
        *,
        letter: Letter,
        actor_user,
        actor_position: Position,
    ) -> Letter:
        """
        Signs an approved letter.
        """

        cls._ensure_position_is_active(actor_position)

        if letter.sender_position_id != actor_position.id:
            raise PermissionDenied(
                "Only the sender position can sign this letter."
            )

        cls._change_status(
            letter=letter,
            to_status=LetterStatus.SIGNED,
        )
        letter.signed_at = timezone.now()
        letter.save(update_fields=["status", "signed_at", "updated_at"])

        cls._log_action(
            letter=letter,
            actor_user=actor_user,
            actor_position=actor_position,
            action_type=LetterActionType.SIGNED,
            description="نامه امضا شد.",
            metadata={
                "from_status": LetterStatus.APPROVED,
                "to_status": LetterStatus.SIGNED,
                "signed_at": letter.signed_at.isoformat(),
            },
        )

        return letter

    @classmethod
    @transaction.atomic
    def number_letter(
        cls,
        *,
        letter: Letter,
        letter_number: str,
        actor_user,
        actor_position: Position,
    ) -> Letter:
        """
        Assigns official number to a signed letter.
        """

        cls._ensure_position_is_active(actor_position)

        cls._change_status(
            letter=letter,
            to_status=LetterStatus.NUMBERED,
        )
        letter.letter_number = letter_number
        letter.numbered_at = timezone.now()
        letter.save(
            update_fields=[
                "status",
                "letter_number",
                "numbered_at",
                "updated_at",
            ]
        )

        cls._log_action(
            letter=letter,
            actor_user=actor_user,
            actor_position=actor_position,
            action_type=LetterActionType.NUMBERED,
            description="نامه شماره‌گذاری شد.",
            metadata={
                "from_status": LetterStatus.SIGNED,
                "to_status": LetterStatus.NUMBERED,
                "letter_number": letter_number,
                "numbered_at": letter.numbered_at.isoformat(),
            },
        )

        return letter

    @classmethod
    @transaction.atomic
    def send_letter(
        cls,
        *,
        letter: Letter,
        actor_user,
        actor_position: Position,
    ) -> Letter:
        """
        Marks numbered letter as sent.
        """

        cls._ensure_position_is_active(actor_position)

        cls._change_status(
            letter=letter,
            to_status=LetterStatus.SENT,
        )
        letter.sent_at = timezone.now()
        letter.save(update_fields=["status", "sent_at", "updated_at"])

        cls._log_action(
            letter=letter,
            actor_user=actor_user,
            actor_position=actor_position,
            action_type=LetterActionType.SENT,
            description="نامه ارسال شد.",
            metadata={
                "from_status": LetterStatus.NUMBERED,
                "to_status": LetterStatus.SENT,
                "sent_at": letter.sent_at.isoformat(),
            },
        )

        return letter

    @classmethod
    @transaction.atomic
    def archive_letter(
        cls,
        *,
        letter: Letter,
        actor_user,
        actor_position: Position,
    ) -> Letter:
        """
        Archives a sent letter.
        """

        cls._ensure_position_is_active(actor_position)

        cls._change_status(
            letter=letter,
            to_status=LetterStatus.ARCHIVED,
        )
        letter.archived_at = timezone.now()
        letter.save(update_fields=["status", "archived_at", "updated_at"])

        cls._log_action(
            letter=letter,
            actor_user=actor_user,
            actor_position=actor_position,
            action_type=LetterActionType.ARCHIVED,
            description="نامه بایگانی شد.",
            metadata={
                "from_status": LetterStatus.SENT,
                "to_status": LetterStatus.ARCHIVED,
                "archived_at": letter.archived_at.isoformat(),
            },
        )

        return letter

    @classmethod
    @transaction.atomic
    def assign_official_number(
        cls,
        *,
        letter,
        actor_user,
        actor_position,
        year: int,
        numbering_rule_code: str = "OFFICIAL_LETTER",
    ):
        letter = letter.__class__.objects.select_for_update().get(id=letter.id)

        if letter.letter_number:
            raise ValidationError("Letter already has an official number.")

        if not actor_position.department:
            raise ValidationError("Actor position must belong to a department.")

        number = NumberingService.generate_number(
            rule_code=numbering_rule_code,
            year=year,
            department=actor_position.department,
            position=actor_position,
        )

        letter.letter_number = number
        letter.save(update_fields=["letter_number", "updated_at"])

        LetterActionLog.objects.create(
            letter=letter,
            actor_user=actor_user,
            actor_position=actor_position,
            action_type=LetterActionType.NUMBER_ASSIGNED,
            description="شماره رسمی برای نامه ثبت شد.",
            metadata={
                "letter_number": number,
                "numbering_rule_code": numbering_rule_code,
                "year": year,
            },
        )

        return letter
