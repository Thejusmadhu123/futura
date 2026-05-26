

from django import forms

from demoapp.models import Product


class productForm(forms.ModelForm):
    class Meta:
        model = Product
        fields ='__all__'
