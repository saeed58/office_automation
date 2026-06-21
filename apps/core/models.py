import uuid
from django.db import models


class BaseModel(models.Model):
    """
    Abstract base model used by all major domain entities.

    - UUID primary key prevents predictable URLs
    - created_at indexed for timeline queries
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
