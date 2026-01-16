from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('api/services/', views.api_services, name='api_services'),
    path('api/pricing-packages/', views.api_pricing_packages, name='api_pricing_packages'),
    path('api/website-plans/', views.api_website_plans, name='api_website_plans'),
    path('api/lms-projects/', views.api_lms_projects, name='api_lms_projects'),
    path('api/contact/', views.api_contact, name='api_contact'),
]
