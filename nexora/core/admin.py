from django.contrib import admin
from .models import Service, PricingPackage, WebsitePlan, LMSProject, Contact

@admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):
    list_display = ('name', 'created_at', 'updated_at')
    search_fields = ('name', 'description')

@admin.register(PricingPackage)
class PricingPackageAdmin(admin.ModelAdmin):
    list_display = ('service', 'name', 'price', 'currency', 'is_popular')
    list_filter = ('service', 'is_popular')
    search_fields = ('name', 'features')

@admin.register(WebsitePlan)
class WebsitePlanAdmin(admin.ModelAdmin):
    list_display = ('name', 'price', 'currency', 'includes_domain_hosting', 'is_popular')
    list_filter = ('includes_domain_hosting', 'is_popular')
    search_fields = ('name', 'features')

@admin.register(LMSProject)
class LMSProjectAdmin(admin.ModelAdmin):
    list_display = ('name', 'created_at')
    search_fields = ('name', 'description')

@admin.register(Contact)
class ContactAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'created_at')
    search_fields = ('name', 'email', 'message')
