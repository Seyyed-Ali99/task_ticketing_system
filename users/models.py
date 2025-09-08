from django.db import models
from django.contrib.auth.models import AbstractBaseUser,Group,Permission
# Create your models here.

GENDER_CHOICES = (('male','male'),('female','female'))
class User(AbstractBaseUser):
    """ This class is implemented for user model which inherits from AbstractUser """

    first_name = models.CharField(max_length=100, blank=False, null=False)

    last_name = models.CharField(max_length=100, blank=False, null=False)

    email = models.EmailField(blank=True,null=True)

    phone_number = models.CharField(max_length=11, blank=False, null=False)

    password = models.CharField(max_length=100, blank=False, null=False)

    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ['email','phone_number']


    groups = models.ManyToManyField(
        Group,
        verbose_name="groups",
        blank=True,
        help_text=(
            "The groups this user belongs to. A user will get all permissions "
            "granted to each of their groups."
        ),
        related_name="User_set",
        related_query_name="user",
    )

    user_permissions = models.ManyToManyField(
        Permission,
        verbose_name="userpermissions",
        blank=True,
        help_text="Specific permissions for this user.",
        related_name="User_set",
        related_query_name="user",
    )


