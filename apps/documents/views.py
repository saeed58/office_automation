import os

from django.conf import settings
from django.contrib.auth.decorators import login_required
from django.core.exceptions import PermissionDenied
from django.http import FileResponse, Http404, HttpResponse
from django.utils.encoding import iri_to_uri
from urllib.parse import quote

from apps.documents.permissions import (
    get_user_first_active_position,
    user_can_access_document_version,
)
from apps.documents.selectors import get_document_version_by_id
from apps.documents.services import LetterDocumentService

def build_content_disposition(filename: str) -> str:
    quoted_filename = quote(filename)
    return f"attachment; filename*=UTF-8''{quoted_filename}"

def _build_file_response(version):
    if not version.file:
        raise Http404("File not found.")

    try:
        file_handle = version.file.open("rb")
    except FileNotFoundError:
        raise Http404("Physical file not found.")

    filename = version.original_filename or os.path.basename(version.file.name)

    response = FileResponse(
        file_handle,
        as_attachment=True,
        filename=filename,
    )

    if version.mime_type:
        response["Content-Type"] = version.mime_type

    response["X-Content-Type-Options"] = "nosniff"

    return response


def _build_x_accel_response(version):
    filename = version.original_filename or os.path.basename(version.file.name)

    response = HttpResponse()
    response["Content-Type"] = version.mime_type or "application/octet-stream"
    # response["Content-Disposition"] = f'attachment; filename="{filename}"'
    response["Content-Disposition"] = build_content_disposition(filename)
    response["X-Accel-Redirect"] = iri_to_uri(
        f"{settings.DOCUMENTS_X_ACCEL_PREFIX}{version.file.name}"
    )
    response["X-Content-Type-Options"] = "nosniff"

    return response


@login_required
def download_document_version(request, version_id):
    version = get_document_version_by_id(version_id)

    if not user_can_access_document_version(request.user, version):
        raise PermissionDenied("You do not have permission to access this file.")

    actor_position = get_user_first_active_position(request.user)

    LetterDocumentService.log_document_download(
        version=version,
        actor_user=request.user,
        actor_position=actor_position,
        request=request,
    )

    if getattr(settings, "DOCUMENTS_USE_X_ACCEL", False):
        return _build_x_accel_response(version)

    return _build_file_response(version)
