from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.db.models import Q
from django.shortcuts import get_object_or_404, redirect, render

from .forms import FraudReportForm
from .models import FraudReport


@login_required(login_url="accounts:login")
def fraud_report_list(request):
    if not request.user.is_employee():
        return redirect("accounts:login")

    query = request.GET.get("q", "")

    reports = FraudReport.objects.filter(
        employee=request.user
    ).select_related("customer", "call_request").order_by("-created_at")

    if query:
        reports = reports.filter(
            Q(report_number__icontains=query) |
            Q(customer__full_name__icontains=query) |
            Q(suspicious_phone__icontains=query) |
            Q(description__icontains=query) |
            Q(custom_fraud_type__icontains=query)
        )

    open_count = reports.filter(status=FraudReport.Status.OPEN).count()
    review_count = reports.filter(status=FraudReport.Status.UNDER_REVIEW).count()
    critical_count = reports.filter(severity=FraudReport.Severity.CRITICAL).count()
    sama_ready_count = reports.filter(is_ready_for_sama_report=True).count()

    new_methods = reports.filter(
        fraud_type=FraudReport.FraudType.OTHER,
        custom_fraud_type__isnull=False
    ).exclude(
        custom_fraud_type=""
    ).order_by("-created_at")[:5]

    return render(request, "fraud_reports/fraud_report_list.html", {
        "reports": reports,
        "query": query,
        "open_count": open_count,
        "review_count": review_count,
        "critical_count": critical_count,
        "sama_ready_count": sama_ready_count,
        "new_methods": new_methods,
    })


@login_required(login_url="accounts:login")
def fraud_report_create(request):
    if not request.user.is_employee():
        return redirect("accounts:login")

    if request.method == "POST":
        form = FraudReportForm(request.POST)

        if form.is_valid():
            report = form.save(commit=False)
            report.employee = request.user
            report.save()

            messages.success(request, "تم إنشاء البلاغ الأمني بنجاح.")
            return redirect("fraud_reports:fraud_report_list")
    else:
        form = FraudReportForm()

    return render(request, "fraud_reports/fraud_report_form.html", {
        "form": form,
        "title": "إضافة بلاغ أمني",
        "button_text": "حفظ البلاغ",
    })


@login_required(login_url="accounts:login")
def fraud_report_detail(request, pk):
    if not request.user.is_employee():
        return redirect("accounts:login")

    from .services import (
        calculate_fraud_risk_score,
        get_risk_level,
        get_similar_reports,
        should_escalate_to_supervisor,
        should_prepare_sama_report,
    )

    report = get_object_or_404(
        FraudReport.objects.select_related("customer", "employee", "call_request"),
        pk=pk,
        employee=request.user
    )

    risk_score = calculate_fraud_risk_score(report)
    similar_reports = get_similar_reports(report)

    return render(request, "fraud_reports/fraud_report_detail.html", {
        "report": report,
        "risk_score": risk_score,
        "risk_level": get_risk_level(risk_score),
        "similar_reports": similar_reports,
        "similar_count": similar_reports.count(),
        "should_escalate": should_escalate_to_supervisor(report),
        "should_prepare_sama": should_prepare_sama_report(report),
    })


@login_required(login_url="accounts:login")
def fraud_report_update(request, pk):
    if not request.user.is_employee():
        return redirect("accounts:login")

    report = get_object_or_404(
        FraudReport,
        pk=pk,
        employee=request.user
    )

    if request.method == "POST":
        form = FraudReportForm(request.POST, instance=report)

        if form.is_valid():
            form.save()
            messages.success(request, "تم تحديث البلاغ الأمني.")
            return redirect("fraud_reports:fraud_report_detail", pk=report.pk)
    else:
        form = FraudReportForm(instance=report)

    return render(request, "fraud_reports/fraud_report_form.html", {
        "form": form,
        "title": "تعديل البلاغ الأمني",
        "button_text": "حفظ التعديلات",
    })


@login_required(login_url="accounts:login")
def fraud_report_delete(request, pk):
    if not request.user.is_employee():
        return redirect("accounts:login")

    report = get_object_or_404(
        FraudReport,
        pk=pk,
        employee=request.user
    )

    if request.method == "POST":
        report.delete()
        messages.success(request, "تم حذف البلاغ الأمني.")
        return redirect("fraud_reports:fraud_report_list")

    return render(request, "fraud_reports/fraud_report_confirm_delete.html", {
        "report": report,
    })