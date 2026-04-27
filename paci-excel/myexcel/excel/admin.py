from django.contrib import admin
from .models import ExcelFile, ExcelSheetData

@admin.register(ExcelFile)
class ExcelFileAdmin(admin.ModelAdmin):
    list_display = ('id', 'uploaded_at')

@admin.register(ExcelSheetData)
class ExcelSheetDataAdmin(admin.ModelAdmin):
    list_display = ('id', 'excel_file', 'sheet_name', 'created_at')
    list_filter = ('sheet_name',)
