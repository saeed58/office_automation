import os

from django.core.exceptions import ValidationError


ALLOWED_DOCUMENT_EXTENSIONS = {
    ".pdf",
    ".doc",
    ".docx",
    ".xls",
    ".xlsx",
    ".jpg",
    ".jpeg",
    ".png",
    ".txt",
}

MAX_DOCUMENT_SIZE_MB = 20


def validate_document_extension(file):
    ext = os.path.splitext(file.name)[1].lower()

    if ext not in ALLOWED_DOCUMENT_EXTENSIONS:
        allowed = ", ".join(sorted(ALLOWED_DOCUMENT_EXTENSIONS))
        raise ValidationError(
            f"Unsupported file extension '{ext}'. Allowed extensions: {allowed}"
        )


def validate_document_size(file):
    max_size = MAX_DOCUMENT_SIZE_MB * 1024 * 1024

    if file.size > max_size:
        raise ValidationError(
            f"File size must not exceed {MAX_DOCUMENT_SIZE_MB} MB."
        )


def validate_document_file(file):
    validate_document_extension(file)
    validate_document_size(file)
