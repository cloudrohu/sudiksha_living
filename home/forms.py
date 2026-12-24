import re

from django import forms

from .models import ContactEnquiry


class ContactEnquiryForm(forms.ModelForm):

    class Meta:
        model = ContactEnquiry
        fields = ["type", "name", "email", "phone", "message"]

    def clean_phone(self):
        phone = self.cleaned_data["phone"].strip()
        if not re.fullmatch(r"[6-9][0-9]{9}", phone):
            raise forms.ValidationError("Enter a valid 10-digit mobile number.")
        return phone