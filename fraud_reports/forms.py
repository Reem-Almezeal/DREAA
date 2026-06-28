from django import forms
from .models import FraudReport


class FraudReportForm(forms.ModelForm):
    class Meta:
        model = FraudReport

        fields = [
            "customer",
            "call_request",
            "fraud_type",
            "custom_fraud_type",
            "severity",
            "status",
            "incident_date",
            "suspicious_phone",
            "suspicious_link",
            "amount",
            "description",
            "action_taken",
            "recommendation",
            "is_customer_account_secured",
            "is_card_blocked",
            "is_escalated_to_supervisor",
            "is_ready_for_sama_report",
        ]

        labels = {
            "customer": "العميل",
            "call_request": "طلب الاتصال المرتبط",
            "fraud_type": "نوع الاحتيال",
            "severity": "مستوى الخطورة",
            "status": "حالة البلاغ",
            "incident_date": "تاريخ الواقعة",
            "suspicious_phone": "رقم الجوال المشبوه",
            "suspicious_link": "الرابط المشبوه",
            "amount": "المبلغ المتأثر",
            "description": "وصف البلاغ",
            "action_taken": "الإجراء المتخذ",
            "recommendation": "التوصية",
            "is_customer_account_secured": "تم تأمين حساب العميل",
            "is_card_blocked": "تم إيقاف البطاقة",
            "is_escalated_to_supervisor": "تم التصعيد للمشرف",
            "is_ready_for_sama_report": "جاهز لتقرير البنك المركزي",
            "custom_fraud_type": "طريقة الاحتيال الجديدة",
        }

        widgets = {
            "customer": forms.Select(attrs={"class": "form-select"}),
            "call_request": forms.Select(attrs={"class": "form-select"}),
            "fraud_type": forms.Select(attrs={"class": "form-select"}),
            "severity": forms.Select(attrs={"class": "form-select"}),
            "status": forms.Select(attrs={"class": "form-select"}),

            "incident_date": forms.DateInput(attrs={
                "class": "form-control",
                "type": "date"
            }),

            "suspicious_phone": forms.TextInput(attrs={
                "class": "form-control",
                "placeholder": "05xxxxxxxx"
            }),

            "suspicious_link": forms.URLInput(attrs={
                "class": "form-control",
                "placeholder": "https://example.com"
            }),

            "amount": forms.NumberInput(attrs={
                "class": "form-control",
                "placeholder": "0.00"
            }),

            "description": forms.Textarea(attrs={
                "class": "form-control",
                "rows": 4,
                "placeholder": "اكتب تفاصيل البلاغ"
            }),

            "action_taken": forms.Textarea(attrs={
                "class": "form-control",
                "rows": 3,
                "placeholder": "مثال: تم تنبيه العميل وإيقاف البطاقة"
            }),

            "recommendation": forms.Textarea(attrs={
                "class": "form-control",
                "rows": 3,
                "placeholder": "مثال: تصعيد البلاغ للمشرف أو متابعة الحساب"
            }),
            "custom_fraud_type": forms.TextInput(attrs={
                "class": "form-control",
                "placeholder": "مثال: انتحال موظف عبر رابط واتساب جديد"
            }),

            "is_customer_account_secured": forms.CheckboxInput(attrs={"class": "form-check-input"}),
            "is_card_blocked": forms.CheckboxInput(attrs={"class": "form-check-input"}),
            "is_escalated_to_supervisor": forms.CheckboxInput(attrs={"class": "form-check-input"}),
            "is_ready_for_sama_report": forms.CheckboxInput(attrs={"class": "form-check-input"}),
        }

    def clean(self):
        cleaned_data = super().clean()
        fraud_type = cleaned_data.get("fraud_type")
        custom_fraud_type = cleaned_data.get("custom_fraud_type")

        if fraud_type == "other" and not custom_fraud_type:
            self.add_error(
                "custom_fraud_type",
                "يرجى كتابة طريقة الاحتيال الجديدة عند اختيار أخرى."
            )

        return cleaned_data