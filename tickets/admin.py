from django.contrib import admin
from .models import Ticket

# Register your models here.

@admin.register(Ticket)
class TicketAdmin(admin.ModelAdmin):
    list_display = ('user__email','priority','status')
    search_fields = ('user__email','priority','status','user__phone_number','user__first_name','user__last_name')
    list_filter = ('priority','status')
