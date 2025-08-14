from django.shortcuts import render, redirect
from rest_framework.permissions import IsAuthenticated, AllowAny
from . models import *
from . serializers import *
from rest_framework import generics




class RegisterView(generics.CreateAPIView):
    queryset = User.objects.all()
    serializer_class = RegisterSerializer
    permission_classes = [AllowAny]



