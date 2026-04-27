from django import forms
from .models import ExcelFile

class ExcelUploadForm(forms.ModelForm):
    class Meta:
        model = ExcelFile
        fields = ['file']
        widgets = {
            'file': forms.FileInput(attrs={'class': 'file-input', 'accept': '.xlsx, .xls'})
        }
