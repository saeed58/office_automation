from django.contrib import admin
from django.contrib.auth.admin import UserAdmin

from .models import User


@admin.register(User)
class CustomUserAdmin(UserAdmin):
    list_display = [
        "username",
        "first_name",
        "last_name",
        "personnel_code",
        "mobile",
        "is_active",
        "is_staff",
    ]
    list_filter = [
        "is_active",
        "is_staff",
        "is_superuser",
    ]
    search_fields = [
        "username",
        "first_name",
        "last_name",
        "personnel_code",
        "mobile",
    ]

    fieldsets = UserAdmin.fieldsets + (
        (
            "اطلاعات سازمانی",
            {
                "fields": (
                    "personnel_code",
                    "mobile",
                )
            },
        ),
    )
