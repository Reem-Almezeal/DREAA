from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.db.models import Q
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone
from .forms import FollowUpForm
from .models import FollowUp


@login_required(login_url="accounts:login")
def followup_list(request):
    if not request.user.is_employee():
        return redirect("accounts:login")

    query = request.GET.get("q", "")

    followups = FollowUp.objects.filter(
        employee=request.user
    ).select_related("customer").order_by("-created_at")

    if query:
        followups = followups.filter(
            Q(customer__full_name__icontains=query) |
            Q(title__icontains=query)
        )

    open_count = followups.filter(
        status=FollowUp.Status.OPEN
    ).count()

    in_progress_count = followups.filter(
        status=FollowUp.Status.IN_PROGRESS
    ).count()

    closed_count = followups.filter(
        status=FollowUp.Status.CLOSED
    ).count()

    overdue_count = sum(
        1 for followup in followups if followup.is_overdue
    )

    return render(request, "followups/followup_list.html", {
        "followups": followups,
        "query": query,
        "open_count": open_count,
        "in_progress_count": in_progress_count,
        "closed_count": closed_count,
        "overdue_count": overdue_count,
    })


@login_required(login_url="accounts:login")
def followup_create(request):
    if not request.user.is_employee():
        return redirect("accounts:login")

    if request.method == "POST":
        form = FollowUpForm(request.POST)

        if form.is_valid():
            followup = form.save(commit=False)
            followup.employee = request.user
            followup.save()

            messages.success(request, "تم إنشاء المتابعة بنجاح.")
            return redirect("followups:followup_list")

    else:
        form = FollowUpForm()

    return render(request, "followups/followup_form.html", {
        "form": form,
        "title": "إضافة متابعة",
        "button_text": "حفظ المتابعة",
    })


@login_required(login_url="accounts:login")
def followup_update(request, pk):
    if not request.user.is_employee():
        return redirect("accounts:login")

    followup = get_object_or_404(
        FollowUp,
        pk=pk,
        employee=request.user
    )

    if request.method == "POST":
        form = FollowUpForm(request.POST, instance=followup)

        if form.is_valid():
            form.save()

            messages.success(request, "تم تحديث المتابعة.")
            return redirect("followups:followup_detail", pk=pk)

    else:
        form = FollowUpForm(instance=followup)

    return render(request, "followups/followup_form.html", {
        "form": form,
        "title": "تعديل المتابعة",
        "button_text": "حفظ التعديلات",
    })


@login_required(login_url="accounts:login")
def followup_detail(request, pk):
    if not request.user.is_employee():
        return redirect("accounts:login")

    followup = get_object_or_404(
        FollowUp.objects.select_related("customer"),
        pk=pk,
        employee=request.user
    )

    return render(request, "followups/followup_detail.html", {
        "followup": followup,
    })


@login_required(login_url="accounts:login")
def followup_delete(request, pk):
    if not request.user.is_employee():
        return redirect("accounts:login")

    followup = get_object_or_404(
        FollowUp,
        pk=pk,
        employee=request.user
    )

    if request.method == "POST":
        followup.delete()

        messages.success(request, "تم حذف المتابعة.")
        return redirect("followups:followup_list")

    return render(request, "followups/followup_confirm_delete.html", {
        "followup": followup,
    })


@login_required(login_url="accounts:login")
def close_followup(request, pk):
    if not request.user.is_employee():
        return redirect("accounts:login")

    followup = get_object_or_404(
        FollowUp,
        pk=pk,
        employee=request.user
    )

    followup.status = FollowUp.Status.CLOSED
    followup.closed_at = timezone.now()
    followup.save()

    messages.success(request, "تم إغلاق المتابعة.")

    return redirect("followups:followup_detail", pk=pk)