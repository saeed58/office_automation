from django.core.exceptions import ValidationError

from apps.letters.models import LetterStatus


ALLOWED_TRANSITIONS = {
    LetterStatus.DRAFT: {
        LetterStatus.IN_REVIEW,
    },
    LetterStatus.IN_REVIEW: {
        LetterStatus.APPROVED,
    },
    LetterStatus.APPROVED: {
        LetterStatus.SIGNED,
    },
    LetterStatus.SIGNED: {
        LetterStatus.NUMBERED,
    },
    LetterStatus.NUMBERED: {
        LetterStatus.SENT,
    },
    LetterStatus.SENT: {
        LetterStatus.ARCHIVED,
    },
    LetterStatus.ARCHIVED: set(),
}


def can_transition(from_status: str, to_status: str) -> bool:
    """
    Returns True if transition from from_status to to_status is allowed.
    """

    return to_status in ALLOWED_TRANSITIONS.get(from_status, set())


def validate_transition(from_status: str, to_status: str) -> None:
    """
    Raises ValidationError if transition is not allowed.
    """

    if not can_transition(from_status, to_status):
        raise ValidationError(
            f"Invalid letter status transition: {from_status} -> {to_status}"
        )
