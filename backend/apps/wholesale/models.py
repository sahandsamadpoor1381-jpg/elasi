from django.db import models


class WholesaleApplication(models.Model):
    class BusinessType(models.TextChoices):
        PARTS_STORE = "parts_store", "Parts store"
        REPAIR_SHOP = "repair_shop", "Repair shop"
        FLEET = "fleet", "Service fleet"
        DISTRIBUTOR = "distributor", "Distributor"

    class MonthlyVolume(models.TextChoices):
        UNDER_50 = "under_50", "Under 50 million Toman"
        FROM_50_TO_200 = "50_200", "50–200 million Toman"
        OVER_200 = "over_200", "Over 200 million Toman"
        UNDECIDED = "undecided", "Undecided"

    class Status(models.TextChoices):
        NEW = "new", "New"
        REVIEWING = "reviewing", "Reviewing"
        CONTACTED = "contacted", "Contacted"
        APPROVED = "approved", "Approved"
        REJECTED = "rejected", "Rejected"

    name = models.CharField(max_length=120)
    mobile = models.CharField(max_length=11, db_index=True)
    business_type = models.CharField(max_length=20, choices=BusinessType.choices)
    city = models.CharField(max_length=80)
    monthly_volume = models.CharField(max_length=20, choices=MonthlyVolume.choices)
    status = models.CharField(max_length=12, choices=Status.choices, default=Status.NEW)
    internal_note = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ("-created_at",)
        verbose_name = "Wholesale application"
        verbose_name_plural = "Wholesale applications"

    def __str__(self):
        return f"{self.name} — {self.mobile}"
