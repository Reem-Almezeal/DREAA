from django.conf import settings
from django.db import models

from customers.models import Customer
from calls.models import CallRequest


class FraudReport(models.Model):

    class FraudType(models.TextChoices):
        BANK_IMPERSONATION = "bank_impersonation", "انتحال جهة بنكية"
        FAKE_CALL = "fake_call", "مكالمة احتيالية"
        OTP_REQUEST = "otp_request", "طلب رمز تحقق"
        CARD_INFO = "card_info", "طلب بيانات البطاقة"
        ACCOUNT_ACCESS = "account_access", "محاولة دخول للحساب"
        MONEY_TRANSFER = "money_transfer", "تحويل مالي مشبوه"
        FAKE_LINK = "fake_link", "رابط مزيف"
        OTHER = "other", "أخرى"

    class Severity(models.TextChoices):
        LOW = "low", "منخفض"
        MEDIUM = "medium", "متوسط"
        HIGH = "high", "مرتفع"
        CRITICAL = "critical", "حرج"

    class Status(models.TextChoices):
        OPEN = "open", "مفتوح"
        UNDER_REVIEW = "under_review", "تحت المراجعة"
        ESCALATED = "escalated", "مرفوع للإدارة"
        REPORTED_TO_SAMA = "reported_to_sama", "مرفوع للبنك المركزي"
        CLOSED = "closed", "مغلق"

    customer = models.ForeignKey(
        Customer,
        on_delete=models.CASCADE,
        related_name="fraud_reports"
    )

    employee = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="fraud_reports"
    )

    call_request = models.ForeignKey(
        CallRequest,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="fraud_reports"
    )

    report_number = models.CharField(
        max_length=50,
        unique=True,
        blank=True
    )

    fraud_type = models.CharField(
        max_length=50,
        choices=FraudType.choices
    )


    custom_fraud_type = models.CharField(
        max_length=150,
        blank=True,
        null=True
    )

    severity = models.CharField(
        max_length=20,
        choices=Severity.choices,
        default=Severity.MEDIUM
    )

    status = models.CharField(
        max_length=30,
        choices=Status.choices,
        default=Status.OPEN
    )

    incident_date = models.DateField()

    suspicious_phone = models.CharField(
        max_length=20,
        blank=True,
        null=True
    )

    suspicious_link = models.URLField(
        blank=True,
        null=True
    )

    amount = models.DecimalField(
        max_digits=12,
        decimal_places=2,
        blank=True,
        null=True
    )

    description = models.TextField()

    action_taken = models.TextField(
        blank=True,
        null=True
    )

    recommendation = models.TextField(
        blank=True,
        null=True
    )

    is_customer_account_secured = models.BooleanField(default=False)
    is_card_blocked = models.BooleanField(default=False)
    is_escalated_to_supervisor = models.BooleanField(default=False)
    is_ready_for_sama_report = models.BooleanField(default=False)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def save(self, *args, **kwargs):
        if not self.report_number:
            count = FraudReport.objects.count() + 1
            self.report_number = f"FRD-{count:06d}"

        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.report_number} - {self.customer.full_name}"