from django.contrib import admin

from apps.documents.models import LetterDocument, LetterDocumentVersion


class LetterDocumentVersionInline(admin.TabularInline):
    model = LetterDocumentVersion
    extra = 0
    fields = [
        "version_number",
        "file",
        "original_filename",
        "file_size",
        "mime_type",
        "checksum_sha256",
        "uploaded_by_user",
        "uploaded_by_position",
        "is_current",
        "created_at",
    ]
    readonly_fields = [
        "version_number",
        "original_filename",
        "file_size",
        "mime_type",
        "checksum_sha256",
        "created_at",
    ]


@admin.register(LetterDocument)
class LetterDocumentAdmin(admin.ModelAdmin):
    list_display = [
        "title",
        "letter",
        "document_type",
        "is_active",
        "uploaded_by_user",
        "uploaded_by_position",
        "created_at",
    ]
    list_filter = [
        "document_type",
        "is_active",
        "created_at",
    ]
    search_fields = [
        "title",
        "description",
        "letter__subject",
        "letter__letter_number",
    ]
    readonly_fields = [
        "id",
        "created_at",
        "updated_at",
    ]
    inlines = [LetterDocumentVersionInline]


@admin.register(LetterDocumentVersion)
class LetterDocumentVersionAdmin(admin.ModelAdmin):
    list_display = [
        "document",
        "version_number",
        "original_filename",
        "file_size",
        "mime_type",
        "is_current",
        "uploaded_by_user",
        "created_at",
    ]
    list_filter = [
        "is_current",
        "mime_type",
        "created_at",
    ]
    search_fields = [
        "document__title",
        "original_filename",
        "checksum_sha256",
    ]
    readonly_fields = [
        "id",
        "created_at",
        "updated_at",
        "original_filename",
        "file_size",
        "mime_type",
        "checksum_sha256",
    ]
