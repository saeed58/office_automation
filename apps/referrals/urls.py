from django.urls import path

from apps.referrals import views


app_name = "referrals"


urlpatterns = [
    path(
        "inbox/",
        views.inbox_view,
        name="inbox",
    ),
    path(
        "sent/",
        views.sent_view,
        name="sent",
    ),
    path(
        "letters/<uuid:letter_id>/refer/",
        views.refer_letter_view,
        name="refer_letter",
    ),
    path(
        "<uuid:referral_id>/seen/",
        views.mark_referral_seen_view,
        name="mark_seen",
    ),
    path(
        "<uuid:referral_id>/complete/",
        views.complete_referral_view,
        name="complete",
    ),
    path(
        "<uuid:referral_id>/return/",
        views.return_referral_view,
        name="return",
    ),
    path(
        "<uuid:referral_id>/cancel/",
        views.cancel_referral_view,
        name="cancel",
    ),
]
