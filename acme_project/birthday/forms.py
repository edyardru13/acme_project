# birthday/forms.py
from django import forms

from birthday.models import Birthday

class BirthdayForm(forms.ModelForm):
    
    class Meta:
        model = Birthday
        fields = '__all__'
        widgets = {
            'birthday': forms.DateInput(
                attrs={'type': 'date'}),
            # 'birthday': forms.DateField(
            #     input_formats=['%Y-%m-%d']
            # )
        }