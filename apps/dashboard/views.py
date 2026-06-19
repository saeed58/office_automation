from django.contrib.auth.decorators import login_required
from django.shortcuts import render


@login_required
def dashboard_view(request):
    position = getattr(request, "current_position", None)

    return render(
        request,
        "dashboard/index.html",
        {
            "current_position": position,
        },
    )
