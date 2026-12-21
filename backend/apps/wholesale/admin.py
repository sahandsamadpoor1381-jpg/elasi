from django.contrib import admin

from .models import WholesaleApplication


@admin.register(WholesaleApplication)
class WholesaleApplicationAdmin(admin.ModelAdmin):
    list_display = ("name", "mobile", "business_type", "city", "monthly_volume", "status", "created_at")
    list_filter = ("status", "business_type", "monthly_volume", "created_at")
    search_fields = ("name", "mobile", "city")
    readonly_fields = ("created_at", "updated_at")
    list_editable = ("status",)
