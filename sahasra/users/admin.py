from django.contrib import admin
from users.models import Smoothie
# Register your models here.

class AdminSmoothie(admin.ModelAdmin):

    list_display = ["id","name","price","description","image"]

    search_fields = ["name"]

admin.site.register(Smoothie,AdminSmoothie)

