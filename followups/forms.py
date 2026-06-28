from django import forms
from .models import FollowUp


class FollowUpForm(forms.ModelForm):
    class Meta:
        model = FollowUp

        fields = [
            "customer",
            "title",
            "reason",
            "notes",
            "priority",
            "status",
            "due_date",
            "due_time",
        ]

        labels = {
            "customer": "العميل",
            "title": "عنوان المتابعة",
            "reason": "سبب المتابعة",
            "notes": "ملاحظات",
            "priority": "الأولوية",
            "status": "الحالة",
            "due_date": "تاريخ المتابعة",
            "due_time": "وقت المتابعة",
        }

        widgets = {
            "customer": forms.Select(attrs={
                "class": "form-select"
            }),

            "title": forms.TextInput(attrs={
                "class": "form-control",
                "placeholder": "مثال: متابعة طلب تمويل"
            }),

            "reason": forms.Textarea(attrs={
                "class": "form-control",
                "rows": 4,
                "placeholder": "اكتب سبب المتابعة"
            }),

            "notes": forms.Textarea(attrs={
                "class": "form-control",
                "rows": 3,
                "placeholder": "ملاحظات إضافية"
            }),

            "priority": forms.Select(attrs={
                "class": "form-select"
            }),

            "status": forms.Select(attrs={
                "class": "form-select"
            }),

            "due_date": forms.DateInput(attrs={
                "class": "form-control",
                "type": "date"
            }),

            "due_time": forms.TimeInput(attrs={
                "class": "form-control",
                "type": "time"
            }),
        }