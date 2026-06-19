from django.contrib import admin

from apps.audit.models import LetterActionLog


@admin.register(LetterActionLog)
class LetterActionLogAdmin(admin.ModelAdmin):
    list_display = [
        "letter",
        "action_type",
        "actor_user",
        "actor_position",
        "created_at",
    ]
    list_filter = [
        "action_type",
        "actor_position__department",
        "created_at",
    ]
    search_fields = [
        "letter__subject",
        "letter__letter_number",
        "actor_user__username",
        "actor_user__first_name",
        "actor_user__last_name",
        "actor_position__title",
    ]
    readonly_fields = [
        "id",
        "letter",
        "actor_user",
        "actor_position",
        "action_type",
        "description",
        "metadata",
        "created_at",
        "updated_at",
    ]

    def has_add_permission(self, request):
        return False

    def has_change_permission(self, request, obj=None):
        return False

    def has_delete_permission(self, request, obj=None):
        return False
