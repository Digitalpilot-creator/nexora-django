from django.shortcuts import render
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.core.mail import send_mail
from django.conf import settings
from .models import Service, PricingPackage, WebsitePlan, LMSProject, Contact
import json

def home(request):
    return render(request, 'index.html')

def api_services(request):
    services = Service.objects.all()
    data = []
    for service in services:
        data.append({
            'id': service.id,
            'name': service.name,
            'description': service.description,
            'icon': service.icon.url if service.icon else None,
        })
    return JsonResponse({'services': data})

def api_pricing_packages(request):
    packages = PricingPackage.objects.all()
    data = []
    for package in packages:
        data.append({
            'id': package.id,
            'service': package.service.name,
            'name': package.name,
            'price': str(package.price),
            'currency': package.currency,
            'features': package.features,
            'is_popular': package.is_popular,
        })
    return JsonResponse({'packages': data})

def api_website_plans(request):
    plans = WebsitePlan.objects.all()
    data = []
    for plan in plans:
        data.append({
            'id': plan.id,
            'name': plan.name,
            'price': str(plan.price),
            'currency': plan.currency,
            'features': plan.features,
            'includes_domain_hosting': plan.includes_domain_hosting,
            'is_popular': plan.is_popular,
        })
    return JsonResponse({'plans': data})

def api_lms_projects(request):
    projects = LMSProject.objects.all()
    data = []
    for project in projects:
        data.append({
            'id': project.id,
            'name': project.name,
            'description': project.description,
            'features': project.features,
            'timeline': project.timeline,
            'pricing_note': project.pricing_note,
        })
    return JsonResponse({'projects': data})

@csrf_exempt
def api_contact(request):
    if request.method == 'POST':
        data = json.loads(request.body)
        contact = Contact.objects.create(
            name=data['name'],
            email=data['email'],
            message=data['message']
        )
        # Send email
        send_mail(
            'New Contact Form Submission',
            f"Name: {contact.name}\nEmail: {contact.email}\nMessage: {contact.message}",
            settings.DEFAULT_FROM_EMAIL,
            ['sheikharslan4565@gmail.com'],
            fail_silently=False,
        )
        return JsonResponse({'status': 'success'})
    return JsonResponse({'status': 'error'})
