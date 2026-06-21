from django.contrib import admin
from django.utils.html import format_html

from apps.referrals.models import Referral, ReferralStatus


@admin.register(Referral)
class ReferralAdmin(admin.ModelAdmin):
    list_display = [
        "letter",
        "from_position",
        "to_position",
        "status_badge",
        "created_by_user",
        "created_at",
        "seen_at",
        "acted_at",
    ]

    list_filter = [
        "status",
        "from_position__department",
        "to_position__department",
        "created_at",
        "seen_at",
        "acted_at",
    ]

    search_fields = [
        "letter__subject",
        "letter__letter_number",
        "from_position__title",
        "to_position__title",
        "created_by_user__username",
        "note",
        "response_note",
    ]

    autocomplete_fields = [
        "letter",
        "from_position",
        "to_position",
        "created_by_user",
        "parent_referral",
    ]

    readonly_fields = [
        "id",
        "status",
        "created_at",
        "updated_at",
        "seen_at",
        "acted_at",
    ]

    fieldsets = [
        (
            "اطلاعات ارجاع",
            {
                "fields": [
                    "id",
                    "letter",
                    "from_position",
                    "to_position",
                    "created_by_user",
                    "parent_referral",
                    "status",
                ]
            },
        ),
        (
            "متن‌ها",
            {
                "fields": [
                    "note",
                    "response_note",
                ]
            },
        ),
        (
            "زمان‌ها",
            {
                "fields": [
                    "created_at",
                    "updated_at",
                    "seen_at",
                    "acted_at",
                ]
            },
        ),
    ]

    @admin.display(description="وضعیت")
    def status_badge(self, obj):
        colors = {
            ReferralStatus.PENDING: "#2563eb",
            ReferralStatus.SEEN: "#7c3aed",
            ReferralStatus.DONE: "#16a34a",
            ReferralStatus.RETURNED: "#dc2626",
            ReferralStatus.CANCELLED: "#6b7280",
        }

        color = colors.get(obj.status, "#6b7280")

        return format_html(
            '<span style="background:{}; color:white; padding:3px 8px; '
            'border-radius:10px; font-size:12px;">{}</span>',
            color,
            obj.get_status_display(),
        )
