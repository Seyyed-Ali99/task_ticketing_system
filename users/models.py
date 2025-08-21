from django.db import models
from django.contrib.auth.models import AbstractUser
# Create your models here.

GENDER_CHOICES = (('male','male'),('female','female'))
class User(AbstractUser):
    """ This class is implemented for user model which inherits from AbstractUser """

    first_name = models.CharField(max_length=100, blank=False, null=False)

    last_name = models.CharField(max_length=100, blank=False, null=False)

    email = models.EmailField(blank=True,null=True)

    gender = models.CharField(max_length=10, blank=False, null=False,choices=GENDER_CHOICES)

    phone_number = models.CharField(max_length=11, blank=False, null=False)

    nationality = models.CharField(max_length=100, blank=False, null=False)

    national_id = models.CharField(max_length=10, blank=False, null=False)

    passport_id = models.CharField(max_length=10, blank=False, null=False)

    password = models.CharField(max_length=100, blank=False, null=False)

    USERNAME_FIELD = 'email'


