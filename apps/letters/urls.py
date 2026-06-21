from django.urls import path
from apps.letters import views

app_name = "letters"


urlpatterns = [
    path(
        "search/",
        views.search_letters_view,
        name="search",
    ),

    path(
        "create/",
        views.create_letter_view,
        name="create",
    ),

    path(
        "<uuid:letter_id>/",
        views.letter_detail_view,
        name="detail",
    ),

    path(
        "<uuid:letter_id>/refer/",
        views.refer_letter_view,
        name="refer",
    ),
]
