from django.contrib import admin
from django.urls import path
from django.views.generic import RedirectView

from resume.views import resumes_view
from vacancy.views import (
    home_view,
    login_view,
    logout_view,
    menu_view,
    new_resume_view,
    new_vacancy_view,
    signup_view,
    vacancies_view,
)


urlpatterns = [
    path("admin/", admin.site.urls),

    path("", menu_view, name="menu"),
    path("home", home_view, name="home"),

    path("vacancies", vacancies_view, name="vacancies"),
    path("resumes", resumes_view, name="resumes"),

    path("signup", signup_view, name="signup"),
    path("login", login_view, name="login"),
    path("logout", logout_view, name="logout"),

    path("vacancy/new", new_vacancy_view, name="new_vacancy"),
    path("resume/new", new_resume_view, name="new_resume"),

    path("signup/", RedirectView.as_view(url="/signup")),
    path("login/", RedirectView.as_view(url="/login")),
    path("logout/", RedirectView.as_view(url="/logout")),
    path("home/", RedirectView.as_view(url="/home")),
    path("vacancy/new/", RedirectView.as_view(url="/vacancy/new")),
    path("resume/new/", RedirectView.as_view(url="/resume/new")),
]
