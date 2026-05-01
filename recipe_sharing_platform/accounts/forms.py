from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.password_validation import validate_password
from .models import Profile

#-----------REGISTRATION FORM ----------------------

class RegisterForm(forms.ModelForm):
    password = forms.CharField(widget=forms.PasswordInput)
    confirm_password = forms.CharField(widget=forms.PasswordInput)

    class Meta:
        model = User
        fields = ["username", "email", "password"]

    #VALIDATION
        def clean(self):
            cleaned_data = super().clean()
            password = cleaned_data.get("password")
            confirm  = cleaned_data.get("confirm_password")

            if password != confirm:
                raise forms.ValidationError("Passwords don't match")

            validate_password(password)

            return cleaned_data

    #HASHED PASSWORD
        def save(self, commit=True):
            user = super().save(commit=False)
            user.set_password(self.cleaned_data["password"])
            if commit:
                user.save()
            return user

#----------- LOGIN FORM ----------------

class LoginForm(forms.ModelForm):
    username = forms.CharField()
    password = forms.CharField(widget=forms.PasswordInput)

#------------- PROFILE FORM -------------

class ProfileForm(forms.ModelForm):
    class Meta:
        model = Profile
        fields = ["bio", "profile_image"]