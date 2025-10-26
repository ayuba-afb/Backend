from django.contrib import admin
from .models import *
# Register your models here.

class Eventadmin(admin.ModelAdmin):
    list_display=("username", "email", "password", "location", "time", "created_at", "date", "image")
    
admin.site.register(Events, Eventadmin)