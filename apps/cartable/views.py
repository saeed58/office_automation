from django.contrib.auth.decorators import login_required
from django.http import JsonResponse

from apps.cartable.selectors import (
    get_user_inbox,
    get_user_pending,
    get_user_sent,
)


@login_required
def inbox_view(request):

    referrals = get_user_inbox(request.user)[:50]

    data = []

    for r in referrals:
        data.append({
            "letter_id": str(r.letter.id),
            "subject": r.letter.subject,
            "from_position": str(r.from_position),
            "to_position": str(r.to_position),
            "status": r.status,
            "created_at": r.created_at.isoformat(),
        })

    return JsonResponse({"results": data})


@login_required
def pending_view(request):

    referrals = get_user_pending(request.user)[:50]

    data = []

    for r in referrals:
        data.append({
            "letter": r.letter.subject,
            "from": str(r.from_position),
            "status": r.status,
        })

    return JsonResponse({"results": data})


@login_required
def sent_view(request):

    referrals = get_user_sent(request.user)[:50]

    data = []

    for r in referrals:
        data.append({
            "letter": r.letter.subject,
            "to": str(r.to_position),
            "status": r.status,
        })

    return JsonResponse({"results": data})
