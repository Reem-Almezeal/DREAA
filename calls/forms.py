from django import forms
from .models import CallRequest


class CallRequestForm(forms.ModelForm):
    class Meta:
        model = CallRequest
        fields = [
            "service_type",
            "reason",
            "priority",
        ]

        widgets = {
            "service_type": forms.Select(attrs={
                "class": "form-select"
            }),

            "reason": forms.Textarea(attrs={
                "class": "form-control",
                "rows": 4,
                "placeholder": "اكتب سبب التواصل"
            }),

            "priority": forms.Select(attrs={
                "class": "form-select"
            }),
        }