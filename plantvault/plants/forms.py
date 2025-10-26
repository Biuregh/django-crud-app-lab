from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from .models import Plant, Watering, Tag

class SignUpForm(UserCreationForm):
    class Meta:
        model = User
        fields = ('username',)

class PlantForm(forms.ModelForm):
    class Meta:
        model = Plant
        exclude = ('owner',)

class WateringForm(forms.ModelForm):
    class Meta:
        model = Watering
        fields = ('plant', 'date', 'notes')

class TagForm(forms.ModelForm):
    class Meta:
        model = Tag
        fields = ('name',)
