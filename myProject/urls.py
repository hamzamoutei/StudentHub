from django.contrib import admin
from django.urls import path

from etudiant import views

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", views.add_show, name="addandshow"),
    path("<int:id>/", views.update_data, name="updatedata"),
    path("delete/<int:id>/", views.delete_data, name="deletedata"),
]
