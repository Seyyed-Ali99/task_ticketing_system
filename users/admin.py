from django.contrib import admin
from .models import User

@admin.register(User)
class UserAdmin(admin.ModelAdmin):
    list_display = ( 'first_name', 'last_name', 'email',)
    search_fields = ('first_name', 'last_name', 'email','phone_number')
    list_filter = ('first_name', 'last_name', 'email',)
# Register your models here.
