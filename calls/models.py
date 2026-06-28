from django.conf import settings
from django.db import models
from django.utils import timezone
from customers.models import Customer


class CallRequest(models.Model):

    class ServiceType(models.TextChoices):
        PERSONAL_FINANCE = "personal_finance", "تمويل شخصي"
        CREDIT_CARD = "credit_card", "بطاقة ائتمانية"
        MONEY_TRANSFER = "money_transfer", "تحويل مالي"
        UPDATE_DATA = "update_data", "تحديث بيانات"
        CUSTOMER_SERVICE = "customer_service", "خدمة عملاء"
        SECURITY_ALERT = "security_alert", "تنبيه أمني"
        OTHER = "other", "أخرى"

    class Priority(models.TextChoices):
        NORMAL = "normal", "عادي"
        IMPORTANT = "important", "مهم"
        URGENT = "urgent", "عاجل"

    class Status(models.TextChoices):
        PENDING = "pending", "بانتظار الموافقة"
        ACCEPTED = "accepted", "تمت الموافقة"
        REJECTED = "rejected", "مرفوض"
        EXPIRED = "expired", "منتهي"
        IN_CALL = "in_call", "المكالمة نشطة"
        COMPLETED = "completed", "مكتمل"
        CANCELLED = "cancelled", "ملغي"

    request_number = models.CharField(
        max_length=50,
        unique=True,
        blank=True
    )

    employee = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="call_requests"
    )

    customer = models.ForeignKey(
        Customer,
        on_delete=models.CASCADE,
        related_name="call_requests"
    )

    service_type = models.CharField(
        max_length=50,
        choices=ServiceType.choices
    )

    reason = models.TextField()

    priority = models.CharField(
        max_length=20,
        choices=Priority.choices,
        default=Priority.NORMAL
    )

    status = models.CharField(
        max_length=20,
        choices=Status.choices,
        default=Status.PENDING
    )

    created_at = models.DateTimeField(auto_now_add=True)

    responded_at = models.DateTimeField(
        null=True,
        blank=True
    )

    expires_at = models.DateTimeField(
        null=True,
        blank=True
    )

    def save(self, *args, **kwargs):

        if not self.request_number:
            count = CallRequest.objects.count() + 1
            self.request_number = f"REQ-{timezone.now().year}-{count:06d}"

        if not self.expires_at:
            self.expires_at = timezone.now() + timezone.timedelta(minutes=2)

        super().save(*args, **kwargs)

    def __str__(self):
        return self.request_number


class CallSession(models.Model):

    class Status(models.TextChoices):
        ACTIVE = "active", "نشطة"
        ENDED = "ended", "منتهية"

    call_request = models.OneToOneField(
        CallRequest,
        on_delete=models.CASCADE,
        related_name="session"
    )

    status = models.CharField(
        max_length=20,
        choices=Status.choices,
        default=Status.ACTIVE
    )

    started_at = models.DateTimeField(
        auto_now_add=True
    )

    ended_at = models.DateTimeField(
        null=True,
        blank=True
    )

    duration_seconds = models.PositiveIntegerField(
        default=0
    )

    def __str__(self):
        return f"Session {self.call_request.request_number}"


class CallLog(models.Model):

    call_request = models.OneToOneField(
        CallRequest,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="log"
    )

    employee = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="call_logs"
    )

    customer = models.ForeignKey(
        Customer,
        on_delete=models.CASCADE,
        related_name="call_logs"
    )

    service_type = models.CharField(
        max_length=50
    )

    reason = models.TextField(
        blank=True,
        null=True
    )

    status = models.CharField(
        max_length=20
    )

    duration_seconds = models.PositiveIntegerField(
        default=0
    )

    summary = models.TextField(
        blank=True,
        null=True
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )
    def __str__(self):
        return f"{self.customer} - {self.status}"