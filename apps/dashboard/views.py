from django.contrib.auth.decorators import login_required
from django.shortcuts import render

from apps.referrals.models import Referral, ReferralStatus
from apps.letters.models import Letter, LetterStatus


@login_required
def dashboard_index(request):

    position = getattr(request, "current_position", None)

    inbox_count = 0
    pending_count = 0
    sent_count = 0
    draft_count = 0
    total_letters = 0
    latest_referrals = []

    if position:

        inbox_qs = Referral.objects.filter(
            to_position=position,
            status__in=[ReferralStatus.PENDING, ReferralStatus.SEEN],
        )

        pending_qs = Referral.objects.filter(
            to_position=position,
            status=ReferralStatus.PENDING,
        )

        sent_qs = Referral.objects.filter(
            from_position=position
        )

        drafts_qs = Letter.objects.filter(
            creator_position=position,
            status=LetterStatus.DRAFT,
        )

        total_letters = Letter.objects.filter(
            creator_position=position
        ).count()

        inbox_count = inbox_qs.count()
        pending_count = pending_qs.count()
        sent_count = sent_qs.count()
        draft_count = drafts_qs.count()

        latest_referrals = inbox_qs.select_related(
            "letter",
            "from_position",
        ).order_by("-created_at")[:5]

    context = {
        "current_position": position,
        "total_letters": total_letters,
        "pending_count": pending_count,
        "sent_count": sent_count,
        "draft_count": draft_count,
        "inbox_count": inbox_count,
        "latest_referrals": latest_referrals,
    }

    return render(request, "dashboard/index.html", context)
