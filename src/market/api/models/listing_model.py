from django.db import models

from ._base import BaseModel


class ListingModel(BaseModel):
    name = models.CharField("Listing name", max_length=60, unique=True)
    description = models.CharField("Listing description", max_length=255)
    published = models.BooleanField(default=False)

    vendor = models.ForeignKey(
        "VendorModel",
        on_delete=models.CASCADE,
        related_name="listings"
    )