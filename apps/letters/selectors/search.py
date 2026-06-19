from dataclasses import dataclass
from datetime import date, datetime
from typing import Optional

from django.db.models import Q

from apps.letters.models import Letter


@dataclass
class LetterSearchQuery:
    q: Optional[str] = None
    letter_number: Optional[str] = None
    subject: Optional[str] = None
    status: Optional[str] = None

    created_from: Optional[date] = None
    created_to: Optional[date] = None

    created_by_user_id: Optional[int] = None
    created_by_position_id: Optional[int] = None

    has_attachments: Optional[bool] = None

    sort: str = "-created_at"


def parse_bool(value):
    if value is None:
        return None

    value = str(value).strip().lower()

    if value in ["true", "1", "yes"]:
        return True

    if value in ["false", "0", "no"]:
        return False

    return None


def parse_date(value):
    if not value:
        return None

    try:
        return datetime.strptime(value, "%Y-%m-%d").date()
    except ValueError:
        return None


def build_search_query(params):

    return LetterSearchQuery(
        q=params.get("q"),
        letter_number=params.get("letter_number"),
        subject=params.get("subject"),
        status=params.get("status"),

        created_from=parse_date(params.get("created_from")),
        created_to=parse_date(params.get("created_to")),

        created_by_user_id=params.get("created_by_user_id"),
        created_by_position_id=params.get("created_by_position_id"),

        has_attachments=parse_bool(params.get("has_attachments")),

        sort=params.get("sort") or "-created_at",
    )


ALLOWED_SORT = {
    "created_at",
    "-created_at",
    "letter_number",
    "-letter_number",
}


def search_letters(query: LetterSearchQuery):

    qs = Letter.objects.all()

    if query.q:
        qs = qs.filter(
            Q(subject__icontains=query.q)
            | Q(body__icontains=query.q)
            | Q(letter_number__icontains=query.q)
        )

    if query.letter_number:
        qs = qs.filter(letter_number__icontains=query.letter_number)

    if query.subject:
        qs = qs.filter(subject__icontains=query.subject)

    if query.status:
        qs = qs.filter(status=query.status)

    if query.created_from:
        qs = qs.filter(created_at__date__gte=query.created_from)

    if query.created_to:
        qs = qs.filter(created_at__date__lte=query.created_to)

    if query.created_by_user_id:
        qs = qs.filter(created_by_user_id=query.created_by_user_id)

    if query.created_by_position_id:
        qs = qs.filter(created_by_position_id=query.created_by_position_id)

    if query.has_attachments is True:
        qs = qs.filter(documents__is_active=True).distinct()

    if query.has_attachments is False:
        qs = qs.exclude(documents__is_active=True).distinct()

    sort = query.sort

    if sort not in ALLOWED_SORT:
        sort = "-created_at"

    qs = qs.order_by(sort)

    return qs.select_related(
        "creator_position",
        "sender_position",
    )
