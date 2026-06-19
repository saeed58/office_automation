import uuid

from django.db import models


class BaseModel(models.Model):
    """
    Base abstract model for main domain entities.

    All important entities use UUID as primary key to prevent predictable URLs
    and to keep records stable across the system lifecycle.
    """

    id = models.UUIDField(
        primary_key=True,
        default=uuid.uuid4,
        editable=False,
        db_index=True,
    )
    created_at = models.DateTimeField(
        auto_now_add=True,
        db_index=True,
    )
    updated_at = models.DateTimeField(
        auto_now=True,
    )

    class Meta:
        abstract = True
