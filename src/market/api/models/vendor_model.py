from django.db import models

from ._base import BaseModel


class VendorModel(BaseModel):
    name = models.CharField("Vendor name", max_length=100, unique=True)
    phone = models.CharField("Vendor phone", max_length=9)
    address = models.TextField("Vendor address")