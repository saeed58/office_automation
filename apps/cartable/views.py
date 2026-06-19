from django.contrib.auth.decorators import login_required
from django.core.paginator import Paginator
from django.shortcuts import render
from django.db.models import Q, Count

from apps.referrals.models import Referral, ReferralStatus
from apps.cartable.selectors import get_inbox_referrals

from .selectors import (
    get_inbox_referrals,
    get_sent_referrals,
    get_returned_referrals,
    get_done_referrals,
    get_pending_referrals,
    get_draft_letters,
)

@login_required
def inbox_view(request):
    position = getattr(request, "current_position", None)

    if position is None:
        return render(
            request,
            "cartable/inbox.html",
            {
                "referrals": [],
                "current_position": None,
                "stats": {
                    "total": 0,
                    "pending": 0,
                    "seen": 0,
                    "returned": 0,
                },
            },
        )

    referrals_qs = get_inbox_referrals(position)

    q = request.GET.get("q")
    if q:
        referrals_qs = referrals_qs.filter(
            Q(letter__subject__icontains=q) |
            Q(letter__letter_number__icontains=q)
        )

    stats_base_qs = Referral.objects.filter(to_position=position)

    stats = {
        "total": stats_base_qs.count(),
        "pending": stats_base_qs.filter(status=ReferralStatus.PENDING).count(),
        "seen": stats_base_qs.filter(status=ReferralStatus.SEEN).count(),
        "returned": stats_base_qs.filter(status=ReferralStatus.RETURNED).count(),
    }

    paginator = Paginator(referrals_qs, 20)
    page_number = request.GET.get("page")
    page_obj = paginator.get_page(page_number)

    return render(
        request,
        "cartable/inbox.html",
        {
            "referrals": page_obj.object_list,
            "page_obj": page_obj,
            "current_position": position,
            "stats": stats,
        },
    )


@login_required
def sent_view(request):

    position = request.current_position

    referrals = get_sent_referrals(position)

    return render(
        request,
        "cartable/sent.html",
        {"referrals": referrals},
    )


@login_required
def returned_view(request):

    position = request.current_position

    referrals = get_returned_referrals(position)

    return render(
        request,
        "cartable/returned.html",
        {"referrals": referrals},
    )


@login_required
def done_view(request):

    position = request.current_position

    referrals = get_done_referrals(position)

    return render(
        request,
        "cartable/done.html",
        {"referrals": referrals},
    )


@login_required
def pending_view(request):

    position = request.current_position

    referrals = get_pending_referrals(position)

    return render(
        request,
        "cartable/pending.html",
        {"referrals": referrals},
    )


@login_required
def drafts_view(request):

    position = request.current_position

    letters = get_draft_letters(position)

    return render(
        request,
        "cartable/drafts.html",
        {"letters": letters},
    )
