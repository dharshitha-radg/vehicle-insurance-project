from django.contrib import admin
from .models import Vehicle, Claim


@admin.register(Vehicle)
class VehicleAdmin(admin.ModelAdmin):
    list_display = ('vehicle_number', 'vehicle_type', 'user')


@admin.register(Claim)
class ClaimAdmin(admin.ModelAdmin):
    list_display = ('vehicle', 'user', 'status', 'created_at')
    list_filter = ('status',)
    search_fields = ('vehicle__vehicle_number', 'user__username')

