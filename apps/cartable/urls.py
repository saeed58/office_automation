from django.urls import path

from .views import inbox_view, pending_view, sent_view

urlpatterns = [
    path("inbox/", inbox_view),
    path("pending/", pending_view),
    path("sent/", sent_view),
]
