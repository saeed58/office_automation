from django.contrib import admin
from django.utils.html import format_html

from apps.letters.models import Letter, LetterStatus


@admin.register(Letter)
class LetterAdmin(admin.ModelAdmin):
    list_display = [
        "subject",
        "letter_number",
        "status_badge",
        "creator_position",
        "sender_position",
        "created_at",
    ]
    list_filter = [
        "status",
        "creator_position__department",
        "sender_position__department",
        "created_at",
    ]
    search_fields = [
        "subject",
        "body",
        "letter_number",
        "creator_position__title",
        "sender_position__title",
    ]
    readonly_fields = [
        "id",
        "created_at",
        "updated_at",
        "signed_at",
        "numbered_at",
        "sent_at",
        "archived_at",
    ]
    autocomplete_fields = [
        "creator_position",
        "sender_position",
    ]

    fieldsets = [
        (
            "اطلاعات اصلی",
            {
                "fields": [
                    "id",
                    "subject",
                    "body",
                    "status",
                    "letter_number",
                ]
            },
        ),
        (
            "سمت‌ها",
            {
                "fields": [
                    "creator_position",
                    "sender_position",
                ]
            },
        ),
        (
            "زمان‌ها",
            {
                "fields": [
                    "created_at",
                    "updated_at",
                    "signed_at",
                    "numbered_at",
                    "sent_at",
                    "archived_at",
                ]
            },
        ),
    ]

    @admin.display(description="وضعیت")
    def status_badge(self, obj):
        colors = {
            LetterStatus.DRAFT: "#6b7280",
            LetterStatus.IN_REVIEW: "#2563eb",
            LetterStatus.APPROVED: "#16a34a",
            LetterStatus.SIGNED: "#7c3aed",
            LetterStatus.NUMBERED: "#ea580c",
            LetterStatus.SENT: "#0891b2",
            LetterStatus.ARCHIVED: "#374151",
        }
        color = colors.get(obj.status, "#6b7280")

        return format_html(
            '<span style="background:{}; color:white; padding:3px 8px; '
            'border-radius:10px; font-size:12px;">{}</span>',
            color,
            obj.get_status_display(),
        )
