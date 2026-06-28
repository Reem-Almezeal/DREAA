from datetime import timedelta
from django.db.models import Count
from django.utils import timezone

from .models import FraudReport


def calculate_fraud_risk_score(report):
    score = 0

    if report.fraud_type == FraudReport.FraudType.OTP_REQUEST:
        score += 30

    if report.fraud_type == FraudReport.FraudType.CARD_INFO:
        score += 25

    if report.fraud_type == FraudReport.FraudType.MONEY_TRANSFER:
        score += 25

    if report.amount and report.amount >= 10000:
        score += 25

    if report.severity == FraudReport.Severity.CRITICAL:
        score += 25
    elif report.severity == FraudReport.Severity.HIGH:
        score += 15
    elif report.severity == FraudReport.Severity.MEDIUM:
        score += 8

    similar_count = get_similar_reports(report).count()

    if similar_count >= 10:
        score += 25
    elif similar_count >= 5:
        score += 15
    elif similar_count >= 2:
        score += 8

    return min(score, 100)


def get_similar_reports(report):
    last_14_days = timezone.now() - timedelta(days=14)

    reports = FraudReport.objects.filter(
        created_at__gte=last_14_days
    ).exclude(id=report.id)

    if report.fraud_type == FraudReport.FraudType.OTHER and report.custom_fraud_type:
        return reports.filter(
            custom_fraud_type__icontains=report.custom_fraud_type
        )

    return reports.filter(
        fraud_type=report.fraud_type
    )


def get_risk_level(score):
    if score >= 80:
        return "حرج"
    if score >= 60:
        return "مرتفع"
    if score >= 35:
        return "متوسط"
    return "منخفض"


def should_escalate_to_supervisor(report):
    score = calculate_fraud_risk_score(report)

    return (
        score >= 70
        or report.severity == FraudReport.Severity.CRITICAL
        or report.is_card_blocked
        or report.amount and report.amount >= 10000
    )


def should_prepare_sama_report(report):
    similar_count = get_similar_reports(report).count()
    score = calculate_fraud_risk_score(report)

    return (
        score >= 80
        or similar_count >= 5
        or report.is_escalated_to_supervisor
    )


def get_top_fraud_patterns(limit=5):
    return (
        FraudReport.objects.values("fraud_type")
        .annotate(total=Count("id"))
        .order_by("-total")[:limit]
    )


def get_new_fraud_methods(limit=5):
    return (
        FraudReport.objects.filter(
            fraud_type=FraudReport.FraudType.OTHER,
            custom_fraud_type__isnull=False
        )
        .exclude(custom_fraud_type="")
        .values("custom_fraud_type")
        .annotate(total=Count("id"))
        .order_by("-total")[:limit]
    )