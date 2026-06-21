# apps/cartable/views.py

from django.contrib.auth.decorators import login_required
from django.shortcuts import render

from apps.cartable import selectors
from apps.cartable.services import CartableService


@login_required
def dashboard_view(request):
    position = request.current_position

    if not position:
        return render(
            request,
            "cartable/dashboard.html",
            {"error": "سمت فعالی انتخاب نشده است."},
        )

    context = CartableService.get_dashboard_data(position)
    return render(request, "cartable/dashboard.html", context)


@login_required
def inbox_view(request):
    position = request.current_position
    referrals = selectors.get_inbox_referrals(position)

    return render(
        request,
        "cartable/inbox.html",
        {"referrals": referrals},
    )


@login_required
def sent_view(request):
    position = request.current_position
    referrals = selectors.get_sent_referrals(position)

    return render(
        request,
        "cartable/sent.html",
        {"referrals": referrals},
    )


@login_required
def done_view(request):
    position = request.current_position
    referrals = selectors.get_done_referrals(position)

    return render(
        request,
        "cartable/done.html",
        {"referrals": referrals},
    )


@login_required
def returned_view(request):
    position = request.current_position
    referrals = selectors.get_returned_referrals(position)

    return render(
        request,
        "cartable/returned.html",
        {"referrals": referrals},
    )
