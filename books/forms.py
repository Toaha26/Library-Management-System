from django import forms
from .models import Book
from django.utils import timezone


class BookForm(forms.ModelForm):
    class Meta:
        model = Book
        fields = ['title', 'author', 'publication_year', 'copies']
        widgets = {
            'title': forms.TextInput(attrs={'class': 'form-control'}),
            'author': forms.TextInput(attrs={'class': 'form-control'}),
            'publication_year': forms.NumberInput(attrs={'class': 'form-control'}),
            'copies': forms.NumberInput(attrs={'class': 'form-control'}),
        }




    def clean_publication_year(self):
        year = self.cleaned_data['publication_year']
        if year > timezone.now().year:
            raise forms.ValidationError('Publication year cannot be in the future.')
        return year