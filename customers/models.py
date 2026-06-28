from django.db import models


class Customer(models.Model):

    class Gender(models.TextChoices):
        MALE = "male", "ذكر"
        FEMALE = "female", "أنثى"

    class AccountType(models.TextChoices):
        CURRENT = "current", "جاري"
        SAVINGS = "savings", "ادخار"
        INVESTMENT = "investment", "استثماري"

    class AccountStatus(models.TextChoices):
        ACTIVE = "active", "نشط"
        FROZEN = "frozen", "مجمد"
        CLOSED = "closed", "مغلق"

    class VerificationStatus(models.TextChoices):
        VERIFIED = "verified", "موثق"
        PENDING = "pending", "بانتظار التحقق"
        SUSPENDED = "suspended", "موقوف"

    full_name = models.CharField(max_length=150)
    national_id = models.CharField(max_length=20, unique=True)
    phone = models.CharField(max_length=20, unique=True)
    email = models.EmailField(blank=True, null=True)

    birth_date = models.DateField(blank=True, null=True)
    gender = models.CharField(max_length=20, choices=Gender.choices, blank=True, null=True)
    nationality = models.CharField(max_length=50, default="سعودي")

    customer_number = models.CharField(max_length=30, unique=True, blank=True)
    account_number = models.CharField(max_length=30, blank=True, null=True)
    iban = models.CharField(max_length=34, blank=True, null=True)

    account_type = models.CharField(
        max_length=20,
        choices=AccountType.choices,
        default=AccountType.CURRENT
    )

    account_status = models.CharField(
        max_length=20,
        choices=AccountStatus.choices,
        default=AccountStatus.ACTIVE
    )

    verification_status = models.CharField(
        max_length=20,
        choices=VerificationStatus.choices,
        default=VerificationStatus.VERIFIED
    )

    city = models.CharField(max_length=80, blank=True, null=True)
    national_address = models.TextField(blank=True, null=True)
    employer = models.CharField(max_length=120, blank=True, null=True)

    uses_mobile_app = models.BooleanField(default=True)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def save(self, *args, **kwargs):
        if not self.customer_number:
            last_id = Customer.objects.count() + 1
            self.customer_number = f"CUST-{last_id:06d}"

        super().save(*args, **kwargs)

    def __str__(self):
        return self.full_name