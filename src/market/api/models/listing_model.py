from django.db import models

from ._base import BaseModel


class Listing(BaseModel):
    name = models.CharField("Listing name", max_length=60, unique=True)
    description = models.CharField("Listing description", max_length=255)
    published = models.BooleanField(default=False)

    vendor = models.ForeignKey(
        "Vendor",
        on_delete=models.CASCADE,
        related_name="listings"
    )

    class Meta:
        ordering = ("name",)