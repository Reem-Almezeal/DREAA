from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect
from django.utils import timezone
from django.http import HttpResponse

from calls.models import CallRequest, CallLog
from followups.models import FollowUp
from fraud_reports.models import FraudReport


@login_required(login_url="accounts:login")
def employee_dashboard(request):
    if not request.user.is_employee():
        return redirect("accounts:login")

    today = timezone.localdate()

    call_requests_count = CallRequest.objects.filter(
        employee=request.user
    ).count()

    today_followups_count = FollowUp.objects.filter(
        employee=request.user,
        due_date=today,
        status=FollowUp.Status.OPEN
    ).count()

    completed_calls_today_count = CallLog.objects.filter(
        employee=request.user,
        status=CallRequest.Status.COMPLETED,
        created_at__date=today
    ).count()

    security_reports_count = FraudReport.objects.filter(
        employee=request.user
    ).count()

    recent_calls = CallLog.objects.filter(
        employee=request.user
    ).select_related("customer").order_by("-created_at")[:5]

    important_alerts = []

    pending_calls = CallRequest.objects.filter(
        employee=request.user,
        status=CallRequest.Status.PENDING
    ).count()

    if pending_calls > 0:
        important_alerts.append({
            "type": "warning",
            "title": "طلبات اتصال بانتظار موافقة العميل",
            "description": f"يوجد {pending_calls} طلب اتصال بانتظار رد العميل."
        })

    fraud_reports = FraudReport.objects.filter(
        employee=request.user,
        status=FraudReport.Status.OPEN
    ).count()

    if fraud_reports > 0:
        important_alerts.append({
            "type": "danger",
            "title": "بلاغات أمنية مفتوحة",
            "description": f"يوجد {fraud_reports} بلاغ أمني بحاجة إلى مراجعة."
        })

    context = {
        "call_requests_count": call_requests_count,
        "today_followups_count": today_followups_count,
        "completed_calls_today_count": completed_calls_today_count,
        "security_reports_count": security_reports_count,
        "recent_calls": recent_calls,
        "important_alerts": important_alerts,
    }

    return render(request, "dashboards/employee/dashboard.html", context)


def supervisor_dashboard(request):
    return HttpResponse("Supervisor Dashboard")


def sama_dashboard(request):
    return HttpResponse("SAMA Dashboard")