# apps/cartable/urls.py

from django.urls import path

from apps.cartable import views

app_name = "cartable"

urlpatterns = [
    path("", views.dashboard_view, name="dashboard"),
    path("inbox/", views.inbox_view, name="inbox"),
    path("sent/", views.sent_view, name="sent"),
    path("done/", views.done_view, name="done"),
    path("returned/", views.returned_view, name="returned"),
]
