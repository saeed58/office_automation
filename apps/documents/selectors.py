from apps.documents.models import LetterDocument, LetterDocumentVersion


def get_letter_documents(letter, *, active_only=True):
    qs = (
        LetterDocument.objects
        .filter(letter=letter)
        .select_related(
            "letter",
            "uploaded_by_user",
            "uploaded_by_position",
        )
        .prefetch_related("versions")
        .order_by("-created_at")
    )

    if active_only:
        qs = qs.filter(is_active=True)

    return qs


def get_letter_attachments(letter, *, active_only=True):
    qs = get_letter_documents(letter, active_only=active_only)
    return qs.filter(document_type="ATTACHMENT")


def get_document_versions(document):
    return (
        LetterDocumentVersion.objects
        .filter(document=document)
        .select_related(
            "document",
            "uploaded_by_user",
            "uploaded_by_position",
        )
        .order_by("-version_number")
    )


def get_current_document_version(document):
    return (
        LetterDocumentVersion.objects
        .filter(document=document, is_current=True)
        .select_related("document")
        .first()
    )


from django.shortcuts import get_object_or_404

from apps.documents.models import LetterDocumentVersion


def get_document_version_by_id(version_id):
    return get_object_or_404(
        LetterDocumentVersion.objects.select_related(
            "document",
            "document__letter",
            "uploaded_by_user",
            "uploaded_by_position",
        ),
        id=version_id,
    )


