from django import forms

class RegisterForm(forms.Form):
    email = forms.CharField(max_length=100)
    last_name = forms.CharField(max_length=100)
    national_ID= forms.CharField(max_length=10)
    image1 = forms.ImageField()
    image2 = forms.ImageField()

class CheckForm(forms.Form):
    national_ID= forms.CharField(max_length=10)