from rest_framework import serializers
from .models import Account
from django.contrib.auth.password_validation import validate_password


class AccountPublicSerializer(serializers.ModelSerializer):
    class Meta:
        model = Account
        fields = ['id', 'username', 'email', 'nationality', 'phone', 'created_at']
        read_only_fields = ['id', 'username', 'email', 'nationality', 'phone', 'created_at']


class LoginSerializer(serializers.Serializer):
    username = serializers.CharField()
    password = serializers.CharField(write_only=True)


class AccountRegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True, min_length=8, )

    class Meta:
        model = Account
        fields = ['username', 'email', 'password', 'nationality', 'phone']
    
    def validate_password(self, value):
        validate_password(value)

        return value
    




class AuthTokenResponseSerializer(serializers.Serializer):
    token = serializers.CharField()
    account = AccountPublicSerializer()
