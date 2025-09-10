from django import forms
from .models import *
from django.utils.translation import gettext_lazy as _




class CategoryForm(forms.ModelForm):
    class Meta:
        model = Category
        fields = ['name']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control','placeholder':'الفيه الجديده'})
        }





class BookForm(forms.ModelForm):
    class Meta:
        model= Book
        fields='__all__'

