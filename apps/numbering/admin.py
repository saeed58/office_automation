from django.contrib import admin

from apps.numbering.models import NumberingRule, NumberingSequence


@admin.register(NumberingRule)
class NumberingRuleAdmin(admin.ModelAdmin):
    list_display = [
        "title",
        "code",
        "scope",
        "reset_period",
        "pattern",
        "sequence_padding",
        "is_active",
    ]
    list_filter = [
        "scope",
        "reset_period",
        "is_active",
    ]
    search_fields = [
        "title",
        "code",
        "pattern",
    ]


@admin.register(NumberingSequence)
class NumberingSequenceAdmin(admin.ModelAdmin):
    list_display = [
        "rule",
        "year",
        "department",
        "position",
        "last_number",
        "created_at",
        "updated_at",
    ]
    list_filter = [
        "rule",
        "year",
        "department",
        "position",
    ]
    search_fields = [
        "rule__title",
        "rule__code",
        "department__title",
        "department__code",
        "position__title",
        "position__code",
    ]
    readonly_fields = [
        "id",
        "created_at",
        "updated_at",
    ]
