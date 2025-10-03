from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from django.contrib.auth import authenticate
from .serializers import RegisterSerializer
from .jwt_utils import create_access_token, create_refresh_token, decode_token

@api_view(['POST'])
@permission_classes([AllowAny])
def register_view(request):
    serializer = RegisterSerializer(data=request.data)
    if serializer.is_valid():
        user = serializer.save()
        access_token = create_access_token(user.id)
        refresh_token = create_refresh_token(user.id)
        return Response({"access": access_token, "refresh": refresh_token})
    return Response(serializer.errors, status=400)

@api_view(['POST'])
@permission_classes([AllowAny])
def login_view(request):
    username = request.data.get("username")
    password = request.data.get("password")
    user = authenticate(username=username, password=password)
    if user:
        access_token = create_access_token(user.id)
        refresh_token = create_refresh_token(user.id)
        return Response({
            "access": access_token, 
            "refresh": refresh_token})
    return Response({
        "error": "Invalid credentials"
        }, status=401)

@api_view(['POST'])
@permission_classes([AllowAny])
def refresh_view(request):
    refresh_token = request.data.get("refresh")
    payload = decode_token(refresh_token)
    if isinstance(payload, str):
        return Response({
            "error": payload}, 
            status=401)
    if payload.get("type") != "refresh":
        return Response({
            "error": "Invalid token type"},
            status=401)
    access_token = create_access_token(payload["user_id"])
    return Response({
        "access": access_token
        })

@api_view(['POST'])
def decode_view(request):
    token = request.data.get("token")
    payload = decode_token(token)
    return Response({"payload": payload})
