from django.contrib import admin

from apps.permissions.models import PositionPermission


@admin.register(PositionPermission)
class PositionPermissionAdmin(admin.ModelAdmin):
    list_display = [
        "position",
        "code",
        "is_active",
        "created_at",
    ]
    list_filter = [
        "code",
        "is_active",
        "position__department",
    ]
    search_fields = [
        "position__title",
        "position__code",
        "note",
    ]
    autocomplete_fields = [
        "position",
    ]
