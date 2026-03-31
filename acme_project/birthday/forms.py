import re

from django import forms
from django.core.exceptions import ValidationError
from django.core.mail import send_mail

from birthday.models import Birthday


BEATLES = {'Джон Леннон', 'Пол Маккартни', 'Джордж Харрисон', 'Ринго Старр'}


class BirthdayForm(forms.ModelForm):
    
    class Meta:
        model = Birthday
        exclude = ('author',)
        # fields = '__all__'
        widgets = {
            'birthday': forms.DateInput(
                format='%Y-%m-%d',
                attrs={
                'type': 'date',
                'class': 'form-control',
                }
            )
        }
    
    def clean_first_name(self):
        first_name = self.cleaned_data['first_name']
        parts = re.split(r'[\s,\.-]', first_name)
        return parts[0]
    
    def clean(self):
        super().clean()
        first_name = self.cleaned_data['first_name']
        last_name = self.cleaned_data['last_name']
        if f'{first_name} {last_name}' in BEATLES:
            send_mail(
                subject='Тема письма',          
                message='Текст сообщения',  
                from_email='from@example.com',
                recipient_list=['to@example.com'],
                fail_silently=True,
            ) 
            raise ValidationError(
                'Мы тоже любим Битлз, но введите, пожалуйста, настоящее имя!'
            )
