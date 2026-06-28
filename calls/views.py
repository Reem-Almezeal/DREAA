from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_POST
from followups.models import FollowUp
from customers.models import Customer
from .forms import CallRequestForm
from .models import CallRequest, CallSession
from .models import CallRequest, CallSession, CallLog

@login_required(login_url="accounts:login")
def select_customer(request):
    if not request.user.is_employee():
        return redirect("accounts:login")

    query = request.GET.get("q", "")

    customers = Customer.objects.all().order_by("full_name")

    if query:
        customers = customers.filter(
            full_name__icontains=query
        )

    return render(request, "calls/select_customer.html", {
        "customers": customers,
        "query": query,
    })


@login_required(login_url="accounts:login")
def create_call_request(request, customer_id):
    if not request.user.is_employee():
        return redirect("accounts:login")

    customer = get_object_or_404(Customer, id=customer_id)

    if request.method == "POST":
        form = CallRequestForm(request.POST)

        if form.is_valid():
            call_request = form.save(commit=False)
            call_request.employee = request.user
            call_request.customer = customer
            call_request.status = CallRequest.Status.PENDING
            call_request.save()

            messages.success(request, "تم إرسال طلب الاتصال للعميل بنجاح.")
            return redirect("calls:call_request_detail", pk=call_request.pk)
    else:
        form = CallRequestForm()

    return render(request, "calls/create_call.html", {
        "form": form,
        "customer": customer,
    })


@login_required(login_url="accounts:login")
def call_request_detail(request, pk):
    if not request.user.is_employee():
        return redirect("accounts:login")

    call_request = get_object_or_404(
        CallRequest.objects.select_related("customer", "employee"),
        pk=pk,
        employee=request.user
    )

    return render(request, "calls/call_request_detail.html", {
        "call_request": call_request
    })


@login_required(login_url="accounts:login")
def active_call(request, pk):
    if not request.user.is_employee():
        return redirect("accounts:login")

    call_request = get_object_or_404(
        CallRequest.objects.select_related("customer", "employee"),
        pk=pk,
        employee=request.user,
    )

    if call_request.status != CallRequest.Status.IN_CALL:
        call_request.status = CallRequest.Status.IN_CALL
        call_request.save()

    session, created = CallSession.objects.get_or_create(
        call_request=call_request
    )

    return render(request, "calls/active_call.html", {
        "call_request": call_request,
        "session": session,
    })


@login_required(login_url="accounts:login")
def call_requests_list(request):
    if not request.user.is_employee():
        return redirect("accounts:login")

    requests = CallRequest.objects.filter(
        employee=request.user
    ).select_related("customer").order_by("-created_at")

    return render(request, "calls/call_requests_list.html", {
        "requests": requests
    })


def customer_incoming_calls_api(request):
    customer_id = request.GET.get("customer_id")

    if not customer_id:
        return JsonResponse({
            "success": False,
            "message": "customer_id is required"
        }, status=400)

    calls = CallRequest.objects.filter(
        customer_id=customer_id,
        status=CallRequest.Status.PENDING,
        expires_at__gt=timezone.now()
    ).select_related("employee", "customer").order_by("-created_at")

    data = []

    for call in calls:
        data.append({
            "id": call.id,
            "request_number": call.request_number,
            "customer_name": call.customer.full_name,
            "employee_name": call.employee.get_full_name() or call.employee.username,"bank_name": "مصرف الراجحي",
            "service_type": call.get_service_type_display(),
            "reason": call.reason,
            "priority": call.get_priority_display(),
            "status": call.status,
            "created_at": call.created_at.isoformat(),
            "expires_at": call.expires_at.isoformat() if call.expires_at else None,
        })

    return JsonResponse({
        "success": True,
        "incoming_calls": data
    })


@csrf_exempt
@require_POST
def customer_accept_call_api(request, pk):
    call_request = get_object_or_404(CallRequest, pk=pk)

    if call_request.status != CallRequest.Status.PENDING:
        return JsonResponse({
            "success": False,
            "message": "Call request is not pending"
        }, status=400)

    call_request.status = CallRequest.Status.ACCEPTED
    call_request.responded_at = timezone.now()
    call_request.save()

    return JsonResponse({
        "success": True,
        "message": "Call accepted",
        "call_id": call_request.id,
        "status": call_request.status
    })


@csrf_exempt
@require_POST
def customer_reject_call_api(request, pk):
    call_request = get_object_or_404(CallRequest, pk=pk)

    if call_request.status != CallRequest.Status.PENDING:
        return JsonResponse({
            "success": False,
            "message": "Call request is not pending"
        }, status=400)

    call_request.status = CallRequest.Status.REJECTED
    call_request.responded_at = timezone.now()
    call_request.save()

    return JsonResponse({
        "success": True,
        "message": "Call rejected",
        "call_id": call_request.id,
        "status": call_request.status
    })


def call_status_api(request, pk):
    call_request = get_object_or_404(CallRequest, pk=pk)

    return JsonResponse({
        "success": True,
        "id": call_request.id,
        "status": call_request.status,
        "status_display": call_request.get_status_display(),
    })


@login_required(login_url="accounts:login")
def cancel_call_request(request, pk):
    if not request.user.is_employee():
        return redirect("accounts:login")

    call_request = get_object_or_404(
        CallRequest,
        pk=pk,
        employee=request.user
    )

    if call_request.status == CallRequest.Status.PENDING:
        call_request.status = CallRequest.Status.CANCELLED
        call_request.save()
        messages.success(request, "تم إلغاء طلب الاتصال.")

    return redirect("calls:call_requests_list")


@login_required(login_url="accounts:login")
def end_call_request(request, pk):
    if not request.user.is_employee():
        return redirect("accounts:login")

    call_request = get_object_or_404(
        CallRequest.objects.select_related("customer"),
        pk=pk,
        employee=request.user
    )

    if request.method == "POST":
        duration_seconds = int(request.POST.get("duration_seconds", 0))
        wants_followup = request.POST.get("wants_followup", "no")
        followup_reason = request.POST.get("followup_reason", "")
        call_summary = request.POST.get("call_summary", "")

        call_request.status = CallRequest.Status.COMPLETED
        call_request.save()

        session = getattr(call_request, "session", None)

        if session:
            session.status = CallSession.Status.ENDED
            session.duration_seconds = duration_seconds
            session.ended_at = timezone.now()
            session.save()

        CallLog.objects.create(
            call_request=call_request,
            employee=request.user,
            customer=call_request.customer,
            service_type=call_request.service_type,
            reason=call_request.reason,
            status=CallRequest.Status.COMPLETED,
            duration_seconds=duration_seconds,
            summary=f"{call_summary}\n\nمتابعة مطلوبة: {wants_followup}\nسبب المتابعة: {followup_reason}"
        )

        if wants_followup == "yes":
            FollowUp.objects.create(
                customer=call_request.customer,
                employee=request.user,
                call_request=call_request,
                title=f"متابعة {call_request.get_service_type_display()}",
                reason=followup_reason or call_request.reason,
                notes=call_summary,
                priority=FollowUp.Priority.MEDIUM,
                status=FollowUp.Status.OPEN,
                due_date=timezone.localdate() + timezone.timedelta(days=1)
            )

            messages.success(request, "تم إنهاء المكالمة وإنشاء متابعة للعميل.")
        else:
            messages.success(request, "تم إنهاء المكالمة وحفظ السجل.")

        return redirect("calls:call_requests_list")

    return redirect("calls:active_call", pk=pk)


@login_required(login_url="accounts:login")
def call_history(request):
    if not request.user.is_employee():
        return redirect("accounts:login")

    query = request.GET.get("q", "")

    logs = CallLog.objects.filter(
        employee=request.user
    ).select_related("customer", "call_request").order_by("-created_at")

    if query:
        logs = logs.filter(
            customer__full_name__icontains=query
        )

    return render(request, "calls/call_history.html", {
        "logs": logs,
        "query": query,
    })







#test
@login_required(login_url="accounts:login")
def test_accept_call(request, pk):
    call_request = get_object_or_404(CallRequest, pk=pk)

    call_request.status = CallRequest.Status.ACCEPTED
    call_request.responded_at = timezone.now()
    call_request.save()

    return redirect("calls:call_request_detail", pk=call_request.pk)