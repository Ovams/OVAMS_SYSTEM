from django import forms
from .models import Transaction, Abonne

class TransactionForm(forms.ModelForm):
    class Meta:
        model = Transaction
        fields = ['abonne', 'type_tr', 'montant', 'devise']
        widgets = {
            'abonne': forms.Select(attrs={'class': 'form-control'}),
            'type_tr': forms.Select(attrs={'class': 'form-control'}),
            'montant': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'Montant'}),
            'devise': forms.Select(attrs={'class': 'form-control'}),
        }