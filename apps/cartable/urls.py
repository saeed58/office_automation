from django.urls import path
from . import views

urlpatterns = [
    path("inbox/", views.inbox_view, name="cartable_inbox"),
    path("sent/", views.sent_view, name="cartable_sent"),
    path("returned/", views.returned_view, name="cartable_returned"),
    path("done/", views.done_view, name="cartable_done"),
    path("pending/", views.pending_view, name="cartable_pending"),
    path("drafts/", views.drafts_view, name="cartable_drafts"),
]