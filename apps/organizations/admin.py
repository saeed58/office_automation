from django.contrib import admin

from .models import Department, Position, PositionAssignment


@admin.register(Department)
class DepartmentAdmin(admin.ModelAdmin):

    list_display = (
        "title",
        "code",
        "parent",
        "is_active",
        "created_at",
    )

    list_filter = (
        "is_active",
    )

    search_fields = (
        "title",
        "code",
    )

    readonly_fields = (
        "id",
        "created_at",
        "updated_at",
    )


@admin.register(Position)
class PositionAdmin(admin.ModelAdmin):

    list_display = (
        "title",
        "code",
        "department",
        "parent",
        "is_active",
        "created_at",
    )

    list_filter = (
        "is_active",
        "department",
    )

    search_fields = (
        "title",
        "code",
        "department__title",
    )

    readonly_fields = (
        "id",
        "created_at",
        "updated_at",
    )

    autocomplete_fields = (
        "department",
        "parent",
    )


@admin.register(PositionAssignment)
class PositionAssignmentAdmin(admin.ModelAdmin):

    list_display = (
        "user",
        "position",
        "is_primary",
        "is_active",
        "started_at",
        "ended_at",
    )

    list_filter = (
        "is_active",
        "is_primary",
        "position__department",
    )

    search_fields = (
        "user__username",
        "user__first_name",
        "user__last_name",
        "position__title",
        "position__code",
    )

    readonly_fields = (
        "id",
        "created_at",
        "updated_at",
    )

    autocomplete_fields = (
        "user",
        "position",
    )
