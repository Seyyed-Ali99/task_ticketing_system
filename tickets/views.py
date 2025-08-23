from django.shortcuts import render,redirect
from .serializers import TicketSerializer
from .models import Ticket
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework.permissions import IsAuthenticated,AllowAny
from rest_framework import permissions

# Create your views here.

class Home(APIView):
    permission_classes = (AllowAny,)
    def get(self,request):
        serializer = TicketSerializer(Ticket.objects.all().order_by('-id')[:3], many=True)
        return Response(serializer.data)



class UserTicketsView(APIView):
    permission_classes = (IsAuthenticated,)
    def get(self,request,*args,**kwargs):
        serializer = TicketSerializer(Ticket.objects.filter(kwargs='id'), many=True)
        return Response(serializer.data)



class UserAddTicketView(APIView):
    permission_classes = (IsAuthenticated,)
    def post(self,request,*args,**kwargs):
        serializer = TicketSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()

        return Response(serializer.data)






