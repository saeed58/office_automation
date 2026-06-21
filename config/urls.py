from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import path, include
from django.contrib.auth import views as auth_views


urlpatterns = [
    path("admin/", admin.site.urls),
    path("cartable/", include("apps.cartable.urls")),
    path("documents/", include("apps.documents.urls")),
    # path("api/letters/", include("apps.letters.urls")),
    # path("api/cartable/", include("apps.cartable.urls")),
    path("dashboard/", include("apps.dashboard.urls")),
    path("letters/", include("apps.letters.urls")),
    path("logout/", auth_views.LogoutView.as_view(), name="logout"),
]


if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    
