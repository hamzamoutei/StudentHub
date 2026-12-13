from django.db import models


class Student(models.Model):
    """A student record managed by the application."""

    name = models.CharField(max_length=150)
    email = models.EmailField(max_length=254, unique=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["name", "id"]
        verbose_name = "student"
        verbose_name_plural = "students"

    def __str__(self):
        return f"{self.name} ({self.email})"
