from rest_framework import generics , status
from rest_framework.response import Response

from .serializers import RegisterSerializer

class RegisterView(generics.CreateAPIView):
    serializer_class = RegisterSerializer

