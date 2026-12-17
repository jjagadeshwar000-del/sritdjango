from django.urls import path

from .views import category_detail, category_list

app_name = "categories"

urlpatterns = [
    path("", category_list, name="list"),
    path("<int:id>/", category_detail, name="detail"),
]
