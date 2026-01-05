# from django.shortcuts import render
# from .serializers import RegisterSerializer
# from rest_framework import generics, permissions

# class RegisterView(generics.CreateAPIView):
#     permission_classes = [permissions.AllowAny]
#     serializer_class = RegisterSerializer

from rest_framework import viewsets, permissions, status
from rest_framework.response import Response
from .serializers import RegisterSerializer

class RegisterViewSet(viewsets.ViewSet):
    permission_classes = [permissions.AllowAny]

    def create(self, request):
        serializer = RegisterSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)
