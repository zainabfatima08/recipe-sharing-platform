from django.views import View
from django.shortcuts import render, redirect
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required
from django.utils.decorators import method_decorator

from .forms import RegisterForm, LoginForm, ProfileForm

#------------ REGISTRATION VIEW ------------------

class RegisterView(View):
    def get(self, request):
        if request.user.is_authenticated:
            return redirect("profile")

        form = RegisterForm()
        return render(request, "accounts/register.html", {"form": form})

    def post(self, request):
        if request.user.is_authenticated:
            return redirect("profile")

        form = RegisterForm(request.POST)

        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect("profile")

        return render(request, "accounts/register.html")

#-------------- LOGIN VIEW ------------------------

class LoginView(View):
    def get(self, request):
        if request.user.is_authenticated:
            return redirect("profile")

        form = LoginForm()
        return render(request, "accounts/login.html", {"form": form})

    def post(self, request):
        if request.user.is_authenticated:
            return redirect("profile")

        form = LoginForm(request.POST)

        if form.is_valid():
            user = authenticate(
                request,
                username = form.cleaned_data["username"],
                password = form.cleaned_data["password"]
            )

            if user is not None:
                login(request, user)
                return redirect("profile")
            else:
                form.add_error(None, "Invalid username or password")

        return render(request, "accounts/login.html", {"form": form})

#------------ LOGOUT VIEW ----------------------

class LogoutView(View):
    def post(self, request):
        logout(request)
        return redirect("login")

#------------ PROFILE VIEW ---------------------

@method_decorator(login_required, name="dispatch")
class ProfileView(View):
    def get(self, request):
        form = ProfileForm(instance=request.user.profile)
        return render(request, "accounts/profile.html", {"form": form})

    def post(self, request):
        form = ProfileForm(
            request.POST,
            request.FILES,
            instance = request.user.profile
        )

        if form.is_valid():
            form.save()
            return redirect("profile")

        return render(request, "accounts/profile.html", {"form": form})
