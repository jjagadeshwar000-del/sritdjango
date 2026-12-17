from django.test import TestCase
from django.urls import reverse
from datetime import date

from .models import Task


class TaskCrudTests(TestCase):
    def test_task_list_is_available(self):
        response = self.client.get(reverse("tasks:list"))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, "tasks/task_list.html")

    def test_task_add_form_is_available(self):
        response = self.client.get(reverse("tasks:add"))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, "tasks/task_form.html")

    def test_create_task_rejects_missing_title(self):
        response = self.client.post(
            reverse("tasks:add"),
            {"title": "", "description": "Description"},
        )
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "This field is required")
        self.assertFalse(Task.objects.exists())

    def test_create_task(self):
        response = self.client.post(
            reverse("tasks:add"),
            {
                "title": "Write report",
                "description": "Finish the monthly report",
                "priority": Task.Priority.HIGH,
                "due_date": "2026-12-20",
                "completed": False,
            },
        )
        self.assertEqual(response.status_code, 302)
        task = Task.objects.get(title="Write report")
        self.assertEqual(task.priority, Task.Priority.HIGH)
        self.assertEqual(task.due_date, date(2026, 12, 20))
        self.assertIsNotNone(task.created_at)
        self.assertIsNotNone(task.updated_at)

    def test_update_task(self):
        task = Task.objects.create(title="Old title", description="Old description")
        response = self.client.post(
            reverse("tasks:edit", args=[task.pk]),
            {
                "title": "New title",
                "description": "New description",
                "priority": Task.Priority.LOW,
                "due_date": "2026-12-22",
                "completed": True,
            },
        )
        self.assertEqual(response.status_code, 302)
        task.refresh_from_db()
        self.assertEqual(task.title, "New title")
        self.assertEqual(task.priority, Task.Priority.LOW)
        self.assertEqual(task.due_date, date(2026, 12, 22))
        self.assertTrue(task.completed)

    def test_toggle_task(self):
        task = Task.objects.create(title="Toggle me", description="Description")
        response = self.client.post(reverse("tasks:toggle", args=[task.pk]))
        self.assertEqual(response.status_code, 302)
        task.refresh_from_db()
        self.assertTrue(task.completed)

    def test_delete_task(self):
        task = Task.objects.create(title="Delete me", description="Description")
        response = self.client.post(reverse("tasks:delete", args=[task.pk]))
        self.assertEqual(response.status_code, 302)
        self.assertFalse(Task.objects.filter(pk=task.pk).exists())
