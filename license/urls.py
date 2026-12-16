from django.urls import path

from . import views

app_name = "license"

urlpatterns = [
    path("", views.activate_view, name="activate"),
]
