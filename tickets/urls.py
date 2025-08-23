from django.urls import path
from .views import Home,UserTicketsView,UserAddTicketView

urlpatterns = [
    path('', Home.as_view(), name='home'),
    path('add/', UserAddTicketView.as_view(), name='add_ticket'),
    path('user_tickets/', UserTicketsView.as_view(), name='user_tickets'),
]