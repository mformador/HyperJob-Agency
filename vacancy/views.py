from django.contrib.auth import login as auth_login, logout as auth_logout
from django.contrib.auth.forms import AuthenticationForm, UserCreationForm
from django.http import HttpResponseForbidden
from django.shortcuts import redirect, render
from django.views.decorators.csrf import csrf_exempt

from .models import Vacancy
from resume.models import Resume


def menu_view(request):
    return render(request, "menu.html")


def vacancies_view(request):
    vacancies = Vacancy.objects.all()
    return render(request, "vacancy/vacancies.html", {"data": vacancies})


def home_view(request):
    return render(request, "home.html")


def signup_view(request):
    if request.method == "POST":
        form = UserCreationForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect("/login")
    else:
        form = UserCreationForm()

    return render(request, "signup.html", {"form": form})


def login_view(request):
    if request.method == "POST":
        form = AuthenticationForm(request, data=request.POST)

        if form.is_valid():
            auth_login(request, form.get_user())
            return redirect("/")
    else:
        form = AuthenticationForm()

    return render(request, "login.html", {"form": form})


def logout_view(request):
    auth_logout(request)
    return redirect("/")


@csrf_exempt
def new_vacancy_view(request):
    if request.method != "POST":
        return HttpResponseForbidden()

    if not request.user.is_authenticated or not request.user.is_staff:
        return HttpResponseForbidden()

    description = request.POST.get("description", "")
    Vacancy.objects.create(description=description, author=request.user)

    return redirect("/home")


@csrf_exempt
def new_resume_view(request):
    if request.method != "POST":
        return HttpResponseForbidden()

    if not request.user.is_authenticated or request.user.is_staff:
        return HttpResponseForbidden()

    description = request.POST.get("description", "")
    Resume.objects.create(description=description, author=request.user)

    return redirect("/home")
