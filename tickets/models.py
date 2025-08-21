from django.db import models
from ..users.models import User
# Create your models here.
SET_POINT_CHOICES = [('teh_imamkhomeiniAP','teh_imamkhomeiniAP'),('teh_mehrabadAP','teh_mehrabadAP'),('Isfahan','Isfahan'),('Mashhad','Mashhad'),('Shiraz','Shiraz')]
OUTTER_DESTINATION_CHOICES = [('istanbul_turkey','istanbul_turkey'),('dubai_uae','dubai_uae'),('beijing_china','beijing_china'),('tokyo_japan','tokyo_japan'),('seoul_korea','seoul_korea')]
INNER_DESTINATION_CHOICES = [('isfahan','isfahan'),('shiraz','shiraz'),('mashhad','mashhad'),('bandarabas','bandarabas')]
AIRLINE_CHOICES = [('Mahan','Mahan'),('Homa','Homa'),('caspian','caspian'),('fly_emirates','fly_emirates'),('turkish_airlines','turkish_airlines'),('lufthansa','lufthansa')]

class Ticket(models.Model):
    """ This class belongs to ticket model which has connection with user to order it """
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    set_point = models.CharField(max_length=100, blank=False, null=False , choices=SET_POINT_CHOICES)
    is_international = models.BooleanField(default=False,null=False,blank=False)
    destination = None
    if not is_international:
        # if the trip was international
        destination = models.CharField(max_length=100, blank=False, null=False, choices=OUTTER_DESTINATION_CHOICES,error_messages="Select Your Destination")

    else :
        #if trip was not international
        destination = models.CharField(max_length=100, blank=False, null=False , choices=INNER_DESTINATION_CHOICES,error_messages="Select Your Destination")


    airlines = models.CharField(max_length=100, blank=False, null=False, choices=AIRLINE_CHOICES ,error_messages=" Select your Airline")

    set_date = models.DateTimeField(auto_now_add=True, blank=False, null=False,error_messages=" Please select date !")
    arrival_time = models.DateTimeField(auto_now_add=True,blank=False,null=False,error_messages=" Please select date !")
