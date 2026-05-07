from django.contrib.auth import authenticate
from drf_spectacular.utils import extend_schema
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .serializers import (
    AccountPublicSerializer,
    AccountRegisterSerializer,
    AuthTokenResponseSerializer,
    LoginSerializer,
)
from rest_framework import status
from rest_framework.authtoken.models import Token
from rest_framework.authentication import TokenAuthentication
from rest_framework.permissions import IsAuthenticated
from rest_framework.decorators import authentication_classes, permission_classes
from .models import Account
from django_ratelimit.decorators import ratelimit

@extend_schema(
    request=LoginSerializer,
    responses={200: AuthTokenResponseSerializer},
)
@ratelimit(key='ip', rate='5/m', method='POST', block=True)  # bloquea la IP si hace más de 5 POST/min
@api_view(['POST'])
def login(request):
    serializer = LoginSerializer(data=request.data)
    if not serializer.is_valid():
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    account = authenticate(
        request,
        username=serializer.validated_data['username'],
        password=serializer.validated_data['password'],
    )
    if account is None:
        return Response(
            {'detail': 'Credenciales inválidas.'},
            status=status.HTTP_401_UNAUTHORIZED,
        )
    token, _ = Token.objects.get_or_create(user=account)
    return Response({
        'token': token.key,
        'account': AccountPublicSerializer(account).data,
    })


@extend_schema(
    request=AccountRegisterSerializer,
    responses={201: AuthTokenResponseSerializer},
)
@api_view(['POST'])
def register(request):
    serializer = AccountRegisterSerializer(data=request.data)
    if not serializer.is_valid():
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    data = serializer.validated_data
    password = data.pop('password')
    account = Account.objects.create_user(**data, password=password)

    token = Token.objects.create(user=account)
    return Response({
        'token': token.key,
        'account': AccountPublicSerializer(account).data,
    }, status=status.HTTP_201_CREATED)

@api_view(['GET'])
@authentication_classes([TokenAuthentication]) # nos permite saber quien es el usuario
@permission_classes([IsAuthenticated]) # nos permite saber si el usuario esta autenticado o no, podemos usar AllowAny IsAdminUser, etc
@extend_schema(responses={200: AccountPublicSerializer},) # Esto es documentacion para la API, asi drf-espectacular lo puede mostrar en la documentacion de la API
def me(request):
    return Response(AccountPublicSerializer(request.user).data)

@api_view(['POST'])
@authentication_classes([TokenAuthentication])
@permission_classes([IsAuthenticated])
@extend_schema(
    responses={200: None},
)
def logout(request):
    Token.objects.filter(user=request.user).delete()
    return Response({
        'detail': 'Sesión cerrada correctamente.',
    })


@api_view(['GET'])
@authentication_classes([TokenAuthentication])
@permission_classes([IsAuthenticated])
@extend_schema(responses={200: AccountPublicSerializer(many=True)},)
def get_users_with_name(request, name):
    accounts = Account.objects.filter(username__icontains=name)
    return Response(AccountPublicSerializer(accounts, many=True).data)