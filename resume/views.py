from django.shortcuts import render

from .models import Resume


def resumes_view(request):
    resumes = Resume.objects.all()
    return render(request, "resume/resumes.html", {"data": resumes})
