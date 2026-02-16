from django import forms
from django.contrib.auth.models import User
from .models import DeliveryPartner

class PartnerRegistrationForm(forms.ModelForm):
    username = forms.CharField(max_length=150)
    password = forms.CharField(widget=forms.PasswordInput)

    class Meta:
        model = DeliveryPartner
        fields = ['phone', 'vehicle_type', 'vehicle_number']
