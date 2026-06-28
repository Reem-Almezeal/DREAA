from django.conf import settings
from django.db import models
from django.utils import timezone

from customers.models import Customer
from calls.models import CallRequest


class FollowUp(models.Model):

    class Priority(models.TextChoices):
        LOW = "low", "منخفضة"
        MEDIUM = "medium", "متوسطة"
        HIGH = "high", "عالية"
        URGENT = "urgent", "عاجلة"

    class Status(models.TextChoices):
        OPEN = "open", "مفتوحة"
        IN_PROGRESS = "in_progress", "قيد المتابعة"
        WAITING_CUSTOMER = "waiting_customer", "بانتظار العميل"
        CONTACTED = "contacted", "تم التواصل"
        CLOSED = "closed", "مغلقة"

    customer = models.ForeignKey(
        Customer,
        on_delete=models.CASCADE,
        related_name="followups"
    )

    employee = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="followups"
    )

    call_request = models.ForeignKey(
        CallRequest,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="followups"
    )

    title = models.CharField(max_length=150)

    reason = models.TextField()

    notes = models.TextField(
        blank=True,
        null=True
    )

    priority = models.CharField(
        max_length=20,
        choices=Priority.choices,
        default=Priority.MEDIUM
    )

    status = models.CharField(
        max_length=30,
        choices=Status.choices,
        default=Status.OPEN
    )

    due_date = models.DateField()

    due_time = models.TimeField(
        blank=True,
        null=True
    )

    closed_at = models.DateTimeField(
        blank=True,
        null=True
    )

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    @property
    def is_overdue(self):
        return self.status != self.Status.CLOSED and self.due_date < timezone.localdate()

    def __str__(self):
        return f"{self.customer.full_name} - {self.title}"