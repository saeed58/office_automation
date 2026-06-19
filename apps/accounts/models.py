from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    """
    Custom user model.

    Important:
    Business ownership in this system belongs to Position, not User.
    User is only the temporary holder/operator of one or more Positions.
    """

    personnel_code = models.CharField(
        max_length=50,
        unique=True,
        null=True,
        blank=True,
        verbose_name="کد پرسنلی",
    )

    mobile = models.CharField(
        max_length=20,
        null=True,
        blank=True,
        verbose_name="موبایل",
    )

    class Meta:
        verbose_name = "کاربر"
        verbose_name_plural = "کاربران"

    def __str__(self):
        full_name = self.get_full_name()
        if full_name:
            return full_name
        return self.username
