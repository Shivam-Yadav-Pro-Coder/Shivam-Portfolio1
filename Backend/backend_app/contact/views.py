from django.shortcuts import render
from django.http import JsonResponse
from .models import ContactMessage

def home(request):
    return render(request, 'index.html')

def submit_contact(request):
    if request.method == "POST":
        name = request.POST.get('name')
        email = request.POST.get('email')
        message = request.POST.get('message')

        if name and email and message:
            ContactMessage.objects.create(name=name, email=email, message=message)
            return JsonResponse({'status': 'success', 'message': 'Message sent successfully!'})
        else:
            return JsonResponse({'status': 'error', 'message': 'All fields are required!'})
    else:
        return JsonResponse({'status': 'error', 'message': 'Invalid request method!'})

