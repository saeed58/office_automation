from apps.numbering.models import NumberingRule, NumberingSequence


def get_active_numbering_rules():
    return NumberingRule.objects.filter(is_active=True).order_by("title")


def get_numbering_rule_by_code(code: str):
    return NumberingRule.objects.get(code=code, is_active=True)


def get_sequences_for_rule(rule):
    return (
        NumberingSequence.objects
        .filter(rule=rule)
        .select_related("rule", "department", "position")
        .order_by("-year", "department__title", "position__title")
    )
