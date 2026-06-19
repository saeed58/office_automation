from django.urls import path

from apps.documents import views


app_name = "documents"

urlpatterns = [
    # path(
    #     "versions/<int:version_id>/download/",
    #     views.download_document_version,
    #     name="download_document_version",
    # ),
    path(
    "versions/<uuid:version_id>/download/",
    views.download_document_version,
    name="download_document_version",
    ),
]
