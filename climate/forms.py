from django import forms
from .models import ClimateRecord

class ClimateRecordForm(forms.ModelForm):
    class Meta:
        model = ClimateRecord
        fields = ['location', 'date', 'temperature', 'rainfall', 'co2_level']
