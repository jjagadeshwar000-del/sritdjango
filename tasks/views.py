from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse_lazy
from django.views.generic import DeleteView, ListView, UpdateView

from .models import Task
from .forms import TaskForm


class TaskListView(ListView):
    model = Task
    template_name = "tasks/task_list.html"
    context_object_name = "tasks"
    ordering = ["completed", "-created_at"]

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["active_count"] = Task.objects.filter(completed=False).count()
        context["completed_count"] = Task.objects.filter(completed=True).count()
        context["total_count"] = Task.objects.count()
        return context


def create_task(request):
    if request.method == "POST":
        form = TaskForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("tasks:list")
    else:
        form = TaskForm()

    return render(request, "tasks/task_form.html", {"form": form})


class TaskUpdateView(UpdateView):
    model = Task
    fields = ["title", "description", "priority", "due_date", "completed"]
    template_name = "tasks/task_form.html"
    success_url = reverse_lazy("tasks:list")


class TaskDeleteView(DeleteView):
    model = Task
    template_name = "tasks/task_confirm_delete.html"
    success_url = reverse_lazy("tasks:list")


def toggle_task(request, pk):
    if request.method == "POST":
        task = get_object_or_404(Task, pk=pk)
        task.completed = not task.completed
        task.save(update_fields=["completed", "updated_at"])
    return redirect("tasks:list")
