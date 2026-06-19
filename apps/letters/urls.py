from django.urls import path

from apps.letters import views


urlpatterns = [
    path(
        "search/",
        views.search_letters_view,
        name="search_letters",
    ),
]
