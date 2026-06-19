from django.core.exceptions import ValidationError
from django.db import IntegrityError, transaction

from apps.numbering.models import (
    NumberingResetPeriod,
    NumberingRule,
    NumberingScope,
    NumberingSequence,
)


class NumberingService:
    """
    Generates safe, unique, sequential letter numbers.

    Important:
    Number generation must always happen through this service.
    """

    @staticmethod
    def _resolve_year(*, rule: NumberingRule, year: int | None) -> int | None:
        if rule.reset_period == NumberingResetPeriod.YEARLY:
            if year is None:
                raise ValidationError("Year is required for yearly numbering.")
            return year

        return None

    @staticmethod
    def _resolve_scope(*, rule: NumberingRule, department=None, position=None):
        """
        Returns normalized department/position based on rule scope.
        """

        if rule.scope == NumberingScope.GLOBAL:
            return None, None

        if rule.scope == NumberingScope.DEPARTMENT:
            if department is None:
                raise ValidationError("Department is required for department-scoped numbering.")
            return department, None

        if rule.scope == NumberingScope.POSITION:
            if position is None:
                raise ValidationError("Position is required for position-scoped numbering.")
            return None, position

        raise ValidationError(f"Unsupported numbering scope: {rule.scope}")

    @staticmethod
    def _format_number(
        *,
        rule: NumberingRule,
        year: int | None,
        department=None,
        position=None,
        sequence_number: int,
    ) -> str:
        sequence = str(sequence_number).zfill(rule.sequence_padding)

        context = {
            "year": year or "",
            "department_code": department.code if department else "",
            "position_code": position.code if position else "",
            "sequence": sequence,
        }

        try:
            return rule.pattern.format(**context)
        except KeyError as exc:
            raise ValidationError(f"Invalid numbering pattern variable: {exc}")

    @classmethod
    @transaction.atomic
    def generate_number(
        cls,
        *,
        rule_code: str,
        year: int | None = None,
        department=None,
        position=None,
    ) -> str:
        rule = NumberingRule.objects.select_for_update().get(
            code=rule_code,
            is_active=True,
        )

        resolved_year = cls._resolve_year(
            rule=rule,
            year=year,
        )

        resolved_department, resolved_position = cls._resolve_scope(
            rule=rule,
            department=department,
            position=position,
        )

        lookup = {
            "rule": rule,
            "year": resolved_year,
            "department": resolved_department,
            "position": resolved_position,
        }

        try:
            sequence = NumberingSequence.objects.create(
                **lookup,
                last_number=0,
            )
        except IntegrityError:
            sequence = NumberingSequence.objects.get(**lookup)

        sequence = NumberingSequence.objects.select_for_update().get(
            id=sequence.id,
        )

        sequence.last_number += 1
        sequence.save(update_fields=["last_number", "updated_at"])

        return cls._format_number(
            rule=rule,
            year=resolved_year,
            department=resolved_department,
            position=resolved_position,
            sequence_number=sequence.last_number,
        )    
