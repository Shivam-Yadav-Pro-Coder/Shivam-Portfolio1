from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('contact/', include('contact.urls')),  # optional for form submissions
    path('', include('contact.urls')),          # makes / point to home
]

