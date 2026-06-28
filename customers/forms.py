from django import forms
from .models import Customer


class CustomerForm(forms.ModelForm):
    class Meta:
        model = Customer
        fields = [
            "full_name",
            "national_id",
            "phone",
            "email",
            "birth_date",
            "gender",
            "nationality",
            "account_number",
            "iban",
            "account_type",
            "account_status",
            "verification_status",
            "city",
            "national_address",
            "employer",
            "uses_mobile_app",
        ]

        labels = {
            "full_name": "الاسم الكامل",
            "national_id": "رقم الهوية",
            "phone": "رقم الجوال",
            "email": "البريد الإلكتروني",
            "birth_date": "تاريخ الميلاد",
            "gender": "الجنس",
            "nationality": "الجنسية",
            "account_number": "رقم الحساب",
            "iban": "رقم الآيبان",
            "account_type": "نوع الحساب",
            "account_status": "حالة الحساب",
            "verification_status": "حالة التحقق",
            "city": "المدينة",
            "national_address": "العنوان الوطني",
            "employer": "جهة العمل",
            "uses_mobile_app": "يستخدم تطبيق العميل",
        }

        widgets = {
            "full_name": forms.TextInput(attrs={"class": "form-control", "placeholder": "الاسم الكامل"}),
            "national_id": forms.TextInput(attrs={"class": "form-control", "placeholder": "رقم الهوية"}),
            "phone": forms.TextInput(attrs={"class": "form-control", "placeholder": "05xxxxxxxx"}),
            "email": forms.EmailInput(attrs={"class": "form-control", "placeholder": "example@email.com"}),

            "birth_date": forms.DateInput(attrs={"class": "form-control", "type": "date"}),
            "gender": forms.Select(attrs={"class": "form-select"}),
            "nationality": forms.TextInput(attrs={"class": "form-control"}),

            "account_number": forms.TextInput(attrs={"class": "form-control", "placeholder": "رقم الحساب"}),
            "iban": forms.TextInput(attrs={"class": "form-control", "placeholder": "SAxxxxxxxxxxxxxxxxxxxx"}),

            "account_type": forms.Select(attrs={"class": "form-select"}),
            "account_status": forms.Select(attrs={"class": "form-select"}),
            "verification_status": forms.Select(attrs={"class": "form-select"}),

            "city": forms.TextInput(attrs={"class": "form-control", "placeholder": "المدينة"}),
            "national_address": forms.Textarea(attrs={"class": "form-control", "rows": 3, "placeholder": "العنوان الوطني"}),
            "employer": forms.TextInput(attrs={"class": "form-control", "placeholder": "جهة العمل"}),

            "uses_mobile_app": forms.CheckboxInput(attrs={"class": "form-check-input"}),
        }

    def clean_phone(self):
        phone = self.cleaned_data.get("phone")

        if phone and not phone.startswith("05"):
            raise forms.ValidationError("رقم الجوال يجب أن يبدأ بـ 05.")

        if phone and len(phone) != 10:
            raise forms.ValidationError("رقم الجوال يجب أن يتكون من 10 أرقام.")

        return phone

    def clean_national_id(self):
        national_id = self.cleaned_data.get("national_id")

        if national_id and len(national_id) != 10:
            raise forms.ValidationError("رقم الهوية يجب أن يتكون من 10 أرقام.")

        return national_id

    def clean_iban(self):
        iban = self.cleaned_data.get("iban")

        if iban and not iban.startswith("SA"):
            raise forms.ValidationError("رقم الآيبان يجب أن يبدأ بـ SA.")

        return iban