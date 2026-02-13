from django.shortcuts import render
from django.core.mail import send_mail
from django.http import HttpResponse
from django.conf import settings

def send_demo_email(request):
    send_mail(
        subject='Zetech Digital School - E-Learning',
        message=(
            'Hi! Friedrick Ochieng,\n\n'
            'You have successfully logged in to your e-learning account.\n\n'
            'Please do not reply to this email.\n\n'
            'Kind regards,\n'
            '— Zetech E-Learning Support'
        ),
        from_email=settings.DEFAULT_FROM_EMAIL,
        recipient_list=['friedrick.ochiengX@zetech.ac.ke'],  # replace with your teacher email
        fail_silently=False,
    )
    return HttpResponse("Demo email sent successfully")

