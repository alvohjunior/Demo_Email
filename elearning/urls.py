from django.urls import path
from .views import send_demo_email

urlpatterns = [
    path('send-demo-email/', send_demo_email),
]
