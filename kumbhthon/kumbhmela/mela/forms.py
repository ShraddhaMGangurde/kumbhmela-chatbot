from django import forms
from .models import (
    Customer,
    Parking,
    PackageBooking,
    ParkingAllotment,
    HotelRegistration,
    Agent,
    Business,
)


class CustomerForm(forms.ModelForm):
    class Meta:
        model = Customer
        fields = "__all__"
        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'form-control',
                'pattern': '[A-Za-z\\s]+',
                'title': 'Name should only contain letters and spaces',
                'oninput': 'this.value = this.value.replace(/[^A-Za-z\\s]/g, "")'
            }),
            'email': forms.EmailInput(attrs={'class': 'form-control'}),
            'gender': forms.Select(attrs={'class': 'form-control'}),
            'age': forms.NumberInput(attrs={'class': 'form-control'}),
            'address': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
            'city': forms.TextInput(attrs={'class': 'form-control'}),
            'mobile_no': forms.TextInput(attrs={
                'class': 'form-control',
                'type': 'tel',
                'pattern': '[0-9]{10}',
                'title': 'Mobile number should be 10 digits',
                'maxlength': '10',
                'oninput': 'this.value = this.value.replace(/[^0-9]/g, "")'
            }),
            'aadhar': forms.TextInput(attrs={
                'class': 'form-control',
                'type': 'text',
                'pattern': '[0-9]{12}',
                'title': 'Aadhar number should be 12 digits',
                'maxlength': '12',
                'oninput': 'this.value = this.value.replace(/[^0-9]/g, "")'
            }),
        }
    
    def clean_name(self):
        name = self.cleaned_data.get('name')
        if name and not name.replace(' ', '').isalpha():
            raise forms.ValidationError("Name should only contain letters and spaces.")
        return name
    
    def clean_mobile_no(self):
        mobile_no = self.cleaned_data.get('mobile_no')
        if mobile_no and not mobile_no.isdigit():
            raise forms.ValidationError("Mobile number should only contain digits.")
        if mobile_no and len(mobile_no) != 10:
            raise forms.ValidationError("Mobile number should be exactly 10 digits.")
        return mobile_no
    
    def clean_aadhar(self):
        aadhar = self.cleaned_data.get('aadhar')
        if aadhar and not aadhar.isdigit():
            raise forms.ValidationError("Aadhar number should only contain digits.")
        if aadhar and len(aadhar) != 12:
            raise forms.ValidationError("Aadhar number should be exactly 12 digits.")
        return aadhar


class ParkingForm(forms.ModelForm):
    class Meta:
        model = Parking
        fields = "__all__"
        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'form-control',
                'pattern': '[A-Za-z\\s]+',
                'title': 'Name should only contain letters and spaces',
                'oninput': 'this.value = this.value.replace(/[^A-Za-z\\s]/g, "")'
            }),
            'mobile_no': forms.TextInput(attrs={
                'class': 'form-control',
                'type': 'tel',
                'pattern': '[0-9]{10}',
                'title': 'Mobile number should be 10 digits',
                'maxlength': '10',
                'oninput': 'this.value = this.value.replace(/[^0-9]/g, "")'
            }),
        }
    
    def clean_name(self):
        name = self.cleaned_data.get('name')
        if name and not name.replace(' ', '').isalpha():
            raise forms.ValidationError("Name should only contain letters and spaces.")
        return name
    
    def clean_mobile_no(self):
        mobile_no = self.cleaned_data.get('mobile_no')
        if mobile_no and not mobile_no.isdigit():
            raise forms.ValidationError("Mobile number should only contain digits.")
        if mobile_no and len(mobile_no) != 10:
            raise forms.ValidationError("Mobile number should be exactly 10 digits.")
        return mobile_no


class PackageForm(forms.ModelForm):
    class Meta:
        model = PackageBooking
        fields = "__all__"
        widgets = {
            "start_date": forms.DateInput(attrs={"type": "date"}),
            'customer_name': forms.TextInput(attrs={
                'class': 'form-control',
                'pattern': '[A-Za-z\\s]+',
                'title': 'Name should only contain letters and spaces',
                'oninput': 'this.value = this.value.replace(/[^A-Za-z\\s]/g, "")'
            }),
            'mobile_no': forms.TextInput(attrs={
                'class': 'form-control',
                'type': 'tel',
                'pattern': '[0-9]{10}',
                'title': 'Mobile number should be 10 digits',
                'maxlength': '10',
                'oninput': 'this.value = this.value.replace(/[^0-9]/g, "")'
            }),
        }
    
    def clean_customer_name(self):
        name = self.cleaned_data.get('customer_name')
        if name and not name.replace(' ', '').isalpha():
            raise forms.ValidationError("Name should only contain letters and spaces.")
        return name
    
    def clean_mobile_no(self):
        mobile_no = self.cleaned_data.get('mobile_no')
        if mobile_no and not mobile_no.isdigit():
            raise forms.ValidationError("Mobile number should only contain digits.")
        if mobile_no and len(mobile_no) != 10:
            raise forms.ValidationError("Mobile number should be exactly 10 digits.")
        return mobile_no


class ParkingAllotmentForm(forms.ModelForm):
    class Meta:
        model = ParkingAllotment
        fields = "__all__"
        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'form-control',
                'pattern': '[A-Za-z\\s]+',
                'title': 'Name should only contain letters and spaces',
                'oninput': 'this.value = this.value.replace(/[^A-Za-z\\s]/g, "")'
            }),
            'mobile_no': forms.TextInput(attrs={
                'class': 'form-control',
                'type': 'tel',
                'pattern': '[0-9]{10}',
                'title': 'Mobile number should be 10 digits',
                'maxlength': '10',
                'oninput': 'this.value = this.value.replace(/[^0-9]/g, "")'
            }),
        }
    
    def clean_name(self):
        name = self.cleaned_data.get('name')
        if name and not name.replace(' ', '').isalpha():
            raise forms.ValidationError("Name should only contain letters and spaces.")
        return name
    
    def clean_mobile_no(self):
        mobile_no = self.cleaned_data.get('mobile_no')
        if mobile_no and not mobile_no.isdigit():
            raise forms.ValidationError("Mobile number should only contain digits.")
        if mobile_no and len(mobile_no) != 10:
            raise forms.ValidationError("Mobile number should be exactly 10 digits.")
        return mobile_no


class HotelForm(forms.ModelForm):
    class Meta:
        model = HotelRegistration
        fields = "__all__"
        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'form-control',
                'pattern': '[A-Za-z\\s]+',
                'title': 'Name should only contain letters and spaces',
                'oninput': 'this.value = this.value.replace(/[^A-Za-z\\s]/g, "")'
            }),
        }
    
    def clean_name(self):
        name = self.cleaned_data.get('name')
        if name and not name.replace(' ', '').isalpha():
            raise forms.ValidationError("Name should only contain letters and spaces.")
        return name


class AgentForm(forms.ModelForm):
    class Meta:
        model = Agent
        fields = "__all__"
        widgets = {
            'agent_id': forms.TextInput(attrs={
                'class': 'form-input-enhanced',
                'placeholder': ' ',
                'required': True
            }),
            'name': forms.TextInput(attrs={
                'class': 'form-input-enhanced',
                'pattern': '[A-Za-z\\s]+',
                'title': 'Name should only contain letters and spaces',
                'oninput': 'this.value = this.value.replace(/[^A-Za-z\\s]/g, "")',
                'placeholder': ' '
            }),
            'mobile_no': forms.TextInput(attrs={
                'class': 'form-input-enhanced',
                'type': 'tel',
                'pattern': '[0-9]{10}',
                'title': 'Mobile number should be 10 digits',
                'maxlength': '10',
                'oninput': 'this.value = this.value.replace(/[^0-9]/g, "")',
                'placeholder': ' '
            }),
            'location': forms.TextInput(attrs={
                'class': 'form-input-enhanced',
                'placeholder': ' '
            }),
            'commission_rate': forms.NumberInput(attrs={
                'class': 'form-input-enhanced',
                'step': '0.01',
                'min': '0',
                'max': '100',
                'placeholder': ' '
            }),
        }
    
    def clean_name(self):
        name = self.cleaned_data.get('name')
        if name and not name.replace(' ', '').isalpha():
            raise forms.ValidationError("Name should only contain letters and spaces.")
        return name
    
    def clean_mobile_no(self):
        mobile_no = self.cleaned_data.get('mobile_no')
        if mobile_no and not mobile_no.isdigit():
            raise forms.ValidationError("Mobile number should only contain digits.")
        if mobile_no and len(mobile_no) != 10:
            raise forms.ValidationError("Mobile number should be exactly 10 digits.")
        return mobile_no


class BusinessForm(forms.ModelForm):
    class Meta:
        model = Business
        fields = "__all__"
        widgets = {
            'business_id': forms.TextInput(attrs={
                'class': 'form-input-enhanced',
                'placeholder': ' ',
                'required': True
            }),
            'shop_no': forms.TextInput(attrs={
                'class': 'form-input-enhanced',
                'placeholder': ' '
            }),
            'lane_no': forms.TextInput(attrs={
                'class': 'form-input-enhanced',
                'placeholder': ' '
            }),
            'area': forms.TextInput(attrs={
                'class': 'form-input-enhanced',
                'placeholder': ' '
            }),
            'business_name': forms.TextInput(attrs={
                'class': 'form-input-enhanced',
                'placeholder': ' '
            }),
            'owner_name': forms.TextInput(attrs={
                'class': 'form-input-enhanced',
                'pattern': '[A-Za-z\\s]+',
                'title': 'Owner name should only contain letters and spaces',
                'oninput': 'this.value = this.value.replace(/[^A-Za-z\\s]/g, "")',
                'placeholder': ' '
            }),
            'business_type': forms.TextInput(attrs={
                'class': 'form-input-enhanced',
                'placeholder': ' '
            }),
            'license_no': forms.TextInput(attrs={
                'class': 'form-input-enhanced',
                'placeholder': ' '
            }),
            'contact_no': forms.TextInput(attrs={
                'class': 'form-input-enhanced',
                'type': 'tel',
                'pattern': '[0-9]{10}',
                'title': 'Contact number should be 10 digits',
                'maxlength': '10',
                'oninput': 'this.value = this.value.replace(/[^0-9]/g, "")',
                'placeholder': ' '
            }),
        }
    
    def clean_owner_name(self):
        name = self.cleaned_data.get('owner_name')
        if name and not name.replace(' ', '').isalpha():
            raise forms.ValidationError("Owner name should only contain letters and spaces.")
        return name
    
    def clean_contact_no(self):
        contact_no = self.cleaned_data.get('contact_no')
        if contact_no and not contact_no.isdigit():
            raise forms.ValidationError("Contact number should only contain digits.")
        if contact_no and len(contact_no) != 10:
            raise forms.ValidationError("Contact number should be exactly 10 digits.")
        return contact_no
