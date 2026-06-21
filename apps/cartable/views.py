# apps/cartable/views.py

from django.shortcuts import render, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.core.paginator import Paginator
from django.db.models import Q
from apps.referrals.models import Referral, ReferralStatus
# فرض می‌کنم سلکتورهای تو در این مسیر هستند، اگر مسیر متفاوته اصلاحش کن
from apps.cartable.selectors import (
    get_inbox_referrals, get_sent_referrals, get_returned_referrals, 
    get_done_referrals, get_pending_referrals, get_draft_letters
)

def _get_common_context(position):
    """تابع کمکی برای محاسبه آمارهای پایه کارتابل"""
    stats_base_qs = Referral.objects.filter(to_position=position)
    return {
        "total": stats_base_qs.count(),
        "pending": stats_base_qs.filter(status=ReferralStatus.PENDING).count(),
        "seen": stats_base_qs.filter(status=ReferralStatus.SEEN).count(),
        "returned": stats_base_qs.filter(status=ReferralStatus.RETURNED).count(),
    }

@login_required
def inbox_view(request):
    position = getattr(request, "current_position", None)
    if not position:
        return render(request, "cartable/inbox.html", {"referrals": [], "stats": {}})

    referrals_qs = get_inbox_referrals(position).select_related('letter', 'from_position')
    
    q = request.GET.get("q")
    if q:
        referrals_qs = referrals_qs.filter(Q(letter__subject__icontains=q) | Q(letter__letter_number__icontains=q))

    paginator = Paginator(referrals_qs, 20)
    page_obj = paginator.get_page(request.GET.get("page"))

    context = {
        "page_obj": page_obj,
        "stats": _get_common_context(position),
        "current_position": position,
    }

    if request.headers.get("HX-Request"):
        return render(request, "cartable/_inbox_list.html", context)
    return render(request, "cartable/inbox.html", context)

@login_required
def referral_detail_preview(request, referral_id):
    position = getattr(request, "current_position", None)
    referral = get_object_or_404(Referral, id=referral_id, to_position=position)
    
    mark_seen_triggered = False
    if referral.status == ReferralStatus.PENDING:
        referral.status = ReferralStatus.SEEN
        referral.save(update_fields=['status'])
        mark_seen_triggered = True

    return render(request, "cartable/_preview_panel.html", {
        "referral": referral,
        "mark_seen_triggered": mark_seen_triggered
    })

@login_required
def sent_view(request):
    position = getattr(request, "current_position", None)
    referrals = get_sent_referrals(position).select_related('letter', 'to_position')
    return render(request, "cartable/sent.html", {"referrals": referrals})

@login_required
def returned_view(request):
    position = getattr(request, "current_position", None)
    referrals = get_returned_referrals(position).select_related('letter', 'from_position')
    return render(request, "cartable/returned.html", {"referrals": referrals})

@login_required
def done_view(request):
    position = getattr(request, "current_position", None)
    referrals = get_done_referrals(position).select_related('letter', 'from_position')
    return render(request, "cartable/done.html", {"referrals": referrals})

@login_required
def pending_view(request):
    position = getattr(request, "current_position", None)
    referrals = get_pending_referrals(position).select_related('letter', 'from_position')
    return render(request, "cartable/pending.html", {"referrals": referrals})

@login_required
def drafts_view(request):
    position = getattr(request, "current_position", None)
    letters = get_draft_letters(position)
    return render(request, "cartable/drafts.html", {"letters": letters})
