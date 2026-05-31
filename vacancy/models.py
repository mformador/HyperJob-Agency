from django.conf import settings
from django.db import models


class Vacancy(models.Model):
    description = models.TextField(max_length=1024)
    author = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)

    class Meta:
        verbose_name_plural = "Vacancies"

    def __str__(self):
        return self.description[:50]
