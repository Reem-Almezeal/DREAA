from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.db.models import Q
from django.shortcuts import get_object_or_404, redirect, render

from calls.models import CallRequest
from .forms import CustomerForm
from .models import Customer


@login_required(login_url="accounts:login")
def customer_list(request):
    if not request.user.is_employee():
        return redirect("accounts:login")

    query = request.GET.get("q", "")

    customers = Customer.objects.all().order_by("-created_at")

    if query:
        customers = customers.filter(
            Q(full_name__icontains=query) |
            Q(national_id__icontains=query) |
            Q(phone__icontains=query) |
            Q(customer_number__icontains=query)
        )

    return render(request, "customers/customer_list.html", {
        "customers": customers,
        "query": query,
    })


@login_required(login_url="accounts:login")
def customer_create(request):
    if not request.user.is_employee():
        return redirect("accounts:login")

    if request.method == "POST":
        form = CustomerForm(request.POST)

        if form.is_valid():
            form.save()
            messages.success(request, "تمت إضافة العميل بنجاح.")
            return redirect("customers:customer_list")
    else:
        form = CustomerForm()

    return render(request, "customers/customer_form.html", {
        "form": form,
        "page_title": "إضافة عميل جديد",
        "button_text": "حفظ العميل",
    })


@login_required(login_url="accounts:login")
def customer_update(request, pk):
    if not request.user.is_employee():
        return redirect("accounts:login")

    customer = get_object_or_404(Customer, pk=pk)

    if request.method == "POST":
        form = CustomerForm(request.POST, instance=customer)

        if form.is_valid():
            form.save()
            messages.success(request, "تم تعديل بيانات العميل بنجاح.")
            return redirect("customers:customer_detail", pk=customer.pk)
    else:
        form = CustomerForm(instance=customer)

    return render(request, "customers/customer_form.html", {
        "form": form,
        "page_title": "تعديل بيانات العميل",
        "button_text": "حفظ التعديلات",
    })


@login_required(login_url="accounts:login")
def customer_detail(request, pk):
    if not request.user.is_employee():
        return redirect("accounts:login")

    customer = get_object_or_404(Customer, pk=pk)

    call_requests = CallRequest.objects.filter(
        customer=customer
    ).order_by("-created_at")

    return render(request, "customers/customer_detail.html", {
        "customer": customer,
        "call_requests": call_requests,
    })


@login_required(login_url="accounts:login")
def customer_delete(request, pk):
    if not request.user.is_employee():
        return redirect("accounts:login")

    customer = get_object_or_404(Customer, pk=pk)

    if request.method == "POST":
        customer.delete()
        messages.success(request, "تم حذف العميل بنجاح.")
        return redirect("customers:customer_list")

    return render(request, "customers/customer_confirm_delete.html", {
        "customer": customer,
    })