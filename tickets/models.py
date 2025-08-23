from django.db import models
from users.models import User
# Create your models here.

STATUS_CHOICES = (('not_answered','not_answered'),('answered','answered'),('received','received'))
PRIORITY_CHOICES = (('normal','normal'),('high','high'),('low','low'))

class Ticket(models.Model):
    """ This class belongs to ticket model which has connection with user to order it """
    user = models.ForeignKey(User, on_delete=models.CASCADE, blank = False, null = False)
    status = models.CharField(max_length=50, choices=STATUS_CHOICES, default='not_answered' , blank = False , null = False)
    description = models.TextField(blank = False, null = False)
    priority = models.CharField(max_length=50, choices=PRIORITY_CHOICES, default='normal',blank = False , null = False)