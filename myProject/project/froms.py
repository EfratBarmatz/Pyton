from django.contrib.auth.forms import UserCreationForm
from django import forms
from .models import User, Apartment,Apply,Image

class CustomUserCreationForm(UserCreationForm):
    class Meta:
        model = User
        fields = ['username', 'first_name', 'last_name', 'email','password1','password2', 'phone', 'isBuyer']

class FilterForm(forms.ModelForm):
    class Meta:
        model=Apartment
        fields=['city','price','floor']
class ApplyForm(forms.ModelForm):
    class Meta:
        model = Apply
        fields = ['message']
class AddApartmentForm(forms.ModelForm):
    class Meta:
        model=Apartment
        fields=['city','price','floor','neighborhood','street','numRooms','isMediation']
class AddImageForm(forms.ModelForm):
    class Meta:
        model=Image
        fields = ['image']