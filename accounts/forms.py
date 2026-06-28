from django import forms
from django.contrib.auth.forms import AuthenticationForm
class LoginForm(AuthenticationForm):
    username = forms.EmailField(
        label="البريد الإلكتروني",
        widget=forms.EmailInput(
            attrs={
                "placeholder": "example@bank.com",
                "class": "form-control"
            }
        )
    )

    password = forms.CharField(
        label="كلمة المرور",
        widget=forms.PasswordInput(
            attrs={
                "placeholder": "********",
                "class": "form-control"
            }
        )
)