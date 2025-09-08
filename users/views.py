from django.shortcuts import render,redirect
from .serializers import UserLoginSerializer, UserRegisterSerializer
from .models import User
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework.permissions import IsAuthenticated
from rest_framework import permissions, status
from django.contrib.auth import login , logout , authenticate


# Create your views here.

class UserRegisterView(APIView):
    permission_classes = (permissions.AllowAny,)
    serializer_class = UserRegisterSerializer
    def post(self, request):
        serializer = self.serializer_class(data=request.data)
        if serializer.is_valid():
            serializer.save()
        return Response(serializer.data ,status=status.HTTP_201_CREATED)



class UserLoginView(APIView):
    permission_classes = (permissions.AllowAny,)
    serializer_class = UserLoginSerializer
    def post(self, request):
        serializer = self.serializer_class(data=request.data)

        if serializer.is_valid():
            email = serializer.data['email']
            password = serializer.data['password']
            user = authenticate(request, username=email, password=password)
            if user:
                login(request, user)
                return Response({'message':'Login Successful'})
            return Response({'error':'Login Failed'})
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
