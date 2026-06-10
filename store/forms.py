# store/forms.py

from django import forms
from .models import Order, ContactMessage


class OrderForm(forms.ModelForm):
    class Meta:
        model = Order
        fields = [
            'first_name', 'last_name', 'email', 'phone',
            'address', 'city', 'zip_code', 'country',
            'payment_method', 'notes',
        ]
        widgets = {
            'first_name': forms.TextInput(attrs={
                'placeholder': 'John',
                'class': 'form-control',
            }),
            'last_name': forms.TextInput(attrs={
                'placeholder': 'Doe',
                'class': 'form-control',
            }),
            'email': forms.EmailInput(attrs={
                'placeholder': 'john@example.com',
                'class': 'form-control',
            }),
            'phone': forms.TextInput(attrs={
                'placeholder': '+1 555 000 0000',
                'class': 'form-control',
            }),
            'address': forms.Textarea(attrs={
                'placeholder': '123 Marina Street, Apt 4',
                'class': 'form-control',
                'rows': 3,
            }),
            'city': forms.TextInput(attrs={
                'placeholder': 'Amsterdam',
                'class': 'form-control',
            }),
            'zip_code': forms.TextInput(attrs={
                'placeholder': '1234 AB',
                'class': 'form-control',
            }),
            'country': forms.TextInput(attrs={
                'placeholder': 'Netherlands',
                'class': 'form-control',
            }),
            'payment_method': forms.Select(attrs={
                'class': 'form-control',
            }),
            'notes': forms.Textarea(attrs={
                'placeholder': 'Any special requests or questions...',
                'class': 'form-control',
                'rows': 4,
            }),
        }


class ContactForm(forms.ModelForm):
    class Meta:
        model = ContactMessage
        fields = ['name', 'email', 'phone', 'subject', 'message']
        widgets = {
            'name': forms.TextInput(attrs={
                'placeholder': 'Your full name',
                'class': 'form-control',
            }),
            'email': forms.EmailInput(attrs={
                'placeholder': 'your@email.com',
                'class': 'form-control',
            }),
            'phone': forms.TextInput(attrs={
                'placeholder': '+1 555 000 0000 (optional)',
                'class': 'form-control',
            }),
            'subject': forms.TextInput(attrs={
                'placeholder': 'e.g. Question about Yamaha F15',
                'class': 'form-control',
            }),
            'message': forms.Textarea(attrs={
                'placeholder': 'Write your message here...',
                'class': 'form-control',
                'rows': 6,
            }),
        }