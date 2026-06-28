from django.contrib import messages
from django.contrib.auth import get_user_model, authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.shortcuts import redirect, render
from django.http import HttpRequest
from .forms import LoginForm

User = get_user_model()


def login_view(request: HttpRequest):
    if request.user.is_authenticated:
        if request.user.is_employee():
            return redirect("dashboards:employee_dashboard")
        if request.user.is_supervisor():
            return redirect("dashboards:supervisor_dashboard")
        if request.user.is_sama():
            return redirect("dashboards:sama_dashboard")

    if request.method == "POST":
        identifier = request.POST.get("username")
        password = request.POST.get("password")

        user_obj = User.objects.filter(email__iexact=identifier).first()

        if user_obj is None:
            user_obj = User.objects.filter(username__iexact=identifier).first()

        if user_obj is not None:
            user = authenticate(
                request,
                username=user_obj.username,
                password=password
            )

            if user is not None:
                if user.status != User.Status.ACTIVE:
                    messages.error(request, "الحساب غير مفعل.")
                    return redirect("accounts:login")

                login(request, user)

                if user.is_employee():
                    return redirect("dashboards:employee_dashboard")
                if user.is_supervisor():
                    return redirect("dashboards:supervisor_dashboard")
                if user.is_sama():
                    return redirect("dashboards:sama_dashboard")

        messages.error(request, "البريد الإلكتروني أو كلمة المرور غير صحيحة.")

    form = LoginForm()
    return render(request, "accounts/login.html", {"form": form})


@login_required(login_url="accounts:login")
def logout_view(request: HttpRequest):
    logout(request)
    messages.success(request, "تم تسجيل الخروج بنجاح.")
    return redirect("accounts:login")