from django.urls import path

from apps.letters import views
app_name = "letters"


urlpatterns = [
    path(
        "search/",
        views.search_letters_view,
        name="search_letters",
    ),

    # path("create/", views.create_letter_view, name="create"),
    # path("<int:pk>/", views.letter_detail_view, name="detail"),
    # path("<int:pk>/refer/", views.refer_letter_view, name="refer"),
]
