from django.shortcuts import render
from django.contrib.auth.decorators import login_required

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

    position = request.current_position

    # print("CURRENT POSITION:", position)

    referrals = get_inbox_referrals(position)

    # print("REFERRAL COUNT:", referrals.count())

    return render(
        request,
        "cartable/inbox.html",
        {
            "referrals": referrals,
            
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
