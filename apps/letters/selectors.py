from django.db.models import Q

from apps.letters.models import Letter


def search_letters(query):

    qs = (
        Letter.objects
        .select_related(
            "creator_position",
            "sender_position",
        )
        .prefetch_related(
            "documents",
        )
    )

    if query.q:
        qs = qs.filter(
            Q(subject__icontains=query.q)
            | Q(body__icontains=query.q)
            | Q(letter_number__icontains=query.q)
        )

    if query.subject:
        qs = qs.filter(subject__icontains=query.subject)

    if query.letter_number:
        qs = qs.filter(letter_number__icontains=query.letter_number)

    if query.status:
        qs = qs.filter(status=query.status)

    if query.created_by_position_id:
        qs = qs.filter(creator_position_id=query.created_by_position_id)

    if query.has_attachments is True:
        qs = qs.filter(documents__is_active=True).distinct()

    if query.has_attachments is False:
        qs = qs.exclude(documents__is_active=True).distinct()

    return qs.order_by(query.sort)
