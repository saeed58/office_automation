# cartable/urls.py
from django.urls import path
from . import views

app_name = "cartable"

urlpatterns = [
    path("inbox/", views.inbox_view, name="inbox"),
    path("referral/<int:referral_id>/preview/", views.referral_detail_preview, name="referral_detail_preview"),
    path("sent/", views.sent_view, name="sent"),
    path("returned/", views.returned_view, name="returned"),
    path("done/", views.done_view, name="done"),
    path("pending/", views.pending_view, name="pending"),
    path("drafts/", views.drafts_view, name="drafts"),
]
