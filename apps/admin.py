from django.contrib import admin
from .models import Employee, LoyaltyCard, Wash

@admin.register(Employee)
class EmployeeAdmin(admin.ModelAdmin):
    list_display = ("name", "commission_percent", "active")

@admin.register(Wash)
class WashAdmin(admin.ModelAdmin):
    list_display = ("created_at", "customer_name", "plate", "service", "car_type", "employee", "price", "status")
    list_filter = ("status", "service", "car_type", "created_at")
    search_fields = ("customer_name", "phone", "plate")

@admin.register(LoyaltyCard)
class LoyaltyCardAdmin(admin.ModelAdmin):
    list_display = ("customer_name", "phone", "paid_washes", "free_washes")
    search_fields = ("customer_name", "phone")
