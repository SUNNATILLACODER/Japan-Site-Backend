from .models import Contact
from rest_framework import serializers
from django.core.validators import RegexValidator

phone_regex = RegexValidator(
    regex=r'^\+?[1-9]\d{7,14}$',
    message="The phone number is in the wrong format. Use international format, e.g. +818019930707."
)


class ContactSerializer(serializers.ModelSerializer):
    name = serializers.CharField(required=True, max_length=100, min_length=2)
    phone_number = serializers.CharField(validators=[phone_regex], max_length=20)
    message = serializers.CharField(required=True, max_length=2000, min_length=2)

    def validate_phone_number(self, value):
        return ''.join(ch for ch in value if ch.isdigit() or ch == '+')

    class Meta:
        model = Contact
        fields = ['name', 'phone_number', 'message']
