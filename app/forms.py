from .models import *
from django.forms import *
from django.contrib.auth.forms import SetPasswordForm

class ChangePasswordForm(SetPasswordForm):
    def __init__(self, *args, **kwargs):
        super(ChangePasswordForm, self).__init__(*args, **kwargs)
        self.fields['new_password1'].widget = PasswordInput(
            attrs={
                "class": "form-control mb-1",
                "required": "true",
                "placeholder": "New Password...",
                "autocomplete": "off"
            }
        )
        self.fields['new_password2'].widget = PasswordInput(
            attrs={
                "class": "form-control",
                "required": "true",
                "placeholder": "Confirm Password...",
                "autocomplete": "off"
            }
        )


class AccountProfileForm(ModelForm):
    class Meta:
        model = Account
        fields = ['dob', 'address', 'nok_name', 'nok_contact']




class CardRequestForm(ModelForm):
    class Meta:
        model = CardRequest
        fields = ['full_name', 'card_type', 'phone', 'address', 'reason']
        widgets = {
            'full_name': TextInput(attrs={'class': 'form-control', 'placeholder': 'Full name on card'}),
            'card_type': Select(attrs={'class': 'form-control'}),
            'phone':     TextInput(attrs={'class': 'form-control', 'placeholder': '+234...'}),
            'address':   Textarea(attrs={'class': 'form-control', 'rows': 3, 'placeholder': 'Billing address'}),
            'reason':    Textarea(attrs={'class': 'form-control', 'rows': 2, 'placeholder': 'Optional note'}),
        }