from django.shortcuts import render, redirect
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required


# Home page view (optional if not already handled by Wagtail)
def home_view(request):
    return render(request, "home/home_page.html")


# 👤 Signup (Create Account)
def signup_view(request):
    if request.method == "POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)  # Auto-login after signup
            return redirect("/")  # Redirect to homepage
    else:
        form = UserCreationForm()
    return render(request, "registration/signup.html", {"form": form})


# Example of a protected page (only for logged-in users)
@login_required
def community_view(request):
    return render(request, "home/community.html")
