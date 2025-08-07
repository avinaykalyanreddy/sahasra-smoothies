
from django import forms
from .models import Smoothie

class ItemForm(forms.ModelForm):

    class Meta :

        model = Smoothie
        fields = ["name","price","description","image"]


