from django.test import TestCase
from django.urls import reverse

from .models import Student


class StudentManagementTests(TestCase):
    def test_add_student(self):
        response = self.client.post(reverse("addandshow"), {
            "name": "Amina Example",
            "email": "amina@example.com",
        })
        self.assertRedirects(response, reverse("addandshow"))
        self.assertTrue(Student.objects.filter(email="amina@example.com").exists())

    def test_duplicate_email_is_rejected(self):
        Student.objects.create(name="First Student", email="same@example.com")
        response = self.client.post(reverse("addandshow"), {
            "name": "Second Student",
            "email": "same@example.com",
        })
        self.assertEqual(response.status_code, 200)
        self.assertEqual(Student.objects.count(), 1)

    def test_update_student(self):
        student = Student.objects.create(name="Old Name", email="old@example.com")
        response = self.client.post(reverse("updatedata", args=[student.pk]), {
            "name": "New Name",
            "email": "new@example.com",
        })
        self.assertRedirects(response, reverse("addandshow"))
        student.refresh_from_db()
        self.assertEqual(student.name, "New Name")

    def test_delete_requires_post(self):
        student = Student.objects.create(name="Delete Me", email="delete@example.com")
        response = self.client.get(reverse("deletedata", args=[student.pk]))
        self.assertEqual(response.status_code, 405)
        self.assertTrue(Student.objects.filter(pk=student.pk).exists())

    def test_delete_student(self):
        student = Student.objects.create(name="Delete Me", email="delete@example.com")
        response = self.client.post(reverse("deletedata", args=[student.pk]))
        self.assertRedirects(response, reverse("addandshow"))
        self.assertFalse(Student.objects.filter(pk=student.pk).exists())
