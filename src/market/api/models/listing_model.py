from django.db import models

from ._base import BaseModel


class Listing(BaseModel):
    name = models.CharField("Listing name", max_length=60, unique=True)
    description = models.CharField("Listing description", max_length=255)
    price = models.PositiveIntegerField()
    published = models.BooleanField(default=False)

    vendor = models.ForeignKey(
        "Vendor",
        on_delete=models.CASCADE,
        related_name="listings"
    )

    def __str__(self) -> str:
        return self.name

    class Meta:
        ordering = ("name",)