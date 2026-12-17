from django.urls import path

from .views import (
    TaskDeleteView,
    TaskListView,
    TaskUpdateView,
    create_task,
    toggle_task,
)

app_name = "tasks"

urlpatterns = [
    path("", TaskListView.as_view(), name="list"),
    path("tasks/add/", create_task, name="add"),
    path("tasks/<int:pk>/edit/", TaskUpdateView.as_view(), name="edit"),
    path("tasks/<int:pk>/delete/", TaskDeleteView.as_view(), name="delete"),
    path("tasks/<int:pk>/toggle/", toggle_task, name="toggle"),
]
