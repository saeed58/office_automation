from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render

from apps.core.pagination import paginate_queryset
from apps.letters.models import Letter
from apps.referrals.forms import (
    ReferralCancelForm,
    ReferralCreateForm,
    ReferralResponseForm,
)
from apps.referrals.models import Referral
from apps.referrals.selectors import (
    get_position_inbox,
    get_position_sent,
)
from apps.referrals.services import ReferralService


@login_required
def inbox_view(request):
    current_position = request.current_position

    qs = get_position_inbox(current_position)

    pagination = paginate_queryset(
        qs,
        request.GET.get("page", 1),
    )

    return render(
        request,
        "referrals/inbox.html",
        {
            "referrals": pagination["items"],
            "pagination": pagination,
            "current_position": current_position,
        },
    )


@login_required
def sent_view(request):
    current_position = request.current_position

    qs = get_position_sent(current_position)

    pagination = paginate_queryset(
        qs,
        request.GET.get("page", 1),
    )

    return render(
        request,
        "referrals/sent.html",
        {
            "referrals": pagination["items"],
            "pagination": pagination,
            "current_position": current_position,
        },
    )


@login_required
def refer_letter_view(request, letter_id):
    letter = get_object_or_404(
        Letter.objects.select_related(
            "creator_position",
            "sender_position",
        ),
        id=letter_id,
    )

    if request.method == "POST":
        form = ReferralCreateForm(request.POST)

        if form.is_valid():
            ReferralService.refer_letter(
                letter=letter,
                from_position=request.current_position,
                to_position=form.cleaned_data["to_position"],
                actor_user=request.user,
                note=form.cleaned_data["note"],
            )

            return redirect("letters:detail", letter_id=letter.id)

    else:
        form = ReferralCreateForm()

    return render(
        request,
        "referrals/refer.html",
        {
            "form": form,
            "letter": letter,
        },
    )


@login_required
def mark_referral_seen_view(request, referral_id):
    referral = get_object_or_404(Referral, id=referral_id)

    ReferralService.mark_as_seen(
        referral=referral,
        actor_user=request.user,
        actor_position=request.current_position,
    )

    return redirect("referrals:inbox")


@login_required
def complete_referral_view(request, referral_id):
    referral = get_object_or_404(
        Referral.objects.select_related("letter"),
        id=referral_id,
    )

    if request.method == "POST":
        form = ReferralResponseForm(request.POST)

        if form.is_valid():
            ReferralService.complete_referral(
                referral=referral,
                actor_user=request.user,
                actor_position=request.current_position,
                response_note=form.cleaned_data["response_note"],
            )

            return redirect("referrals:inbox")

    else:
        form = ReferralResponseForm()

    return render(
        request,
        "referrals/complete.html",
        {
            "form": form,
            "referral": referral,
        },
    )


@login_required
def return_referral_view(request, referral_id):
    referral = get_object_or_404(
        Referral.objects.select_related("letter"),
        id=referral_id,
    )

    if request.method == "POST":
        form = ReferralResponseForm(request.POST)

        if form.is_valid():
            ReferralService.return_referral(
                referral=referral,
                actor_user=request.user,
                actor_position=request.current_position,
                response_note=form.cleaned_data["response_note"],
            )

            return redirect("referrals:inbox")

    else:
        form = ReferralResponseForm()

    return render(
        request,
        "referrals/return.html",
        {
            "form": form,
            "referral": referral,
        },
    )


@login_required
def cancel_referral_view(request, referral_id):
    referral = get_object_or_404(
        Referral.objects.select_related("letter"),
        id=referral_id,
    )

    if request.method == "POST":
        form = ReferralCancelForm(request.POST)

        if form.is_valid():
            ReferralService.cancel_referral(
                referral=referral,
                actor_user=request.user,
                actor_position=request.current_position,
                reason=form.cleaned_data["reason"],
            )

            return redirect("referrals:sent")

    else:
        form = ReferralCancelForm()

    return render(
        request,
        "referrals/cancel.html",
        {
            "form": form,
            "referral": referral,
        },
    )
