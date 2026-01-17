from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),                  # homepage
    path('submit/', views.submit_contact, name='submit_contact'),  # form submission
]

