import pandas as pd
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from .models import ExcelFile, ExcelSheetData
from .forms import ExcelUploadForm
import os

def upload_file(request):
    if request.method == 'POST':
        form = ExcelUploadForm(request.POST, request.FILES)
        if form.is_valid():
            excel_file = form.save()
            return redirect('select_sheet', file_id=excel_file.id)
    else:
        form = ExcelUploadForm()
    return render(request, 'excel/upload.html', {'form': form})

def select_sheet(request, file_id):
    excel_file = get_object_or_404(ExcelFile, id=file_id)
    file_path = excel_file.file.path
    
    try:
        # Load Excel file to get sheet names
        xl = pd.ExcelFile(file_path)
        sheets = xl.sheet_names
    except Exception as e:
        messages.error(request, f"Error reading Excel file: {e}")
        return redirect('upload_file')

    if request.method == 'POST':
        selected_sheet = request.POST.get('sheet_name')
        if selected_sheet in sheets:
            try:
                # Read specific sheet
                df = pd.read_excel(file_path, sheet_name=selected_sheet)
                
                # Use pandas to_json to handle serialization (handles Timestamp, NaT, NaN, etc.)
                import json
                json_data = df.to_json(orient='records', date_format='iso')
                data = json.loads(json_data)
                
                # Save to database
                for row in data:
                    ExcelSheetData.objects.create(
                        excel_file=excel_file,
                        sheet_name=selected_sheet,
                        row_data=row
                    )
                
                messages.success(request, f"Successfully imported {len(data)} rows from sheet '{selected_sheet}'.")
                return redirect('display_data', file_id=excel_file.id, sheet_name=selected_sheet)
            except Exception as e:
                messages.error(request, f"Error processing sheet: {e}")
        else:
            messages.error(request, "Invalid sheet selection.")

    return render(request, 'excel/select_sheet.html', {
        'excel_file': excel_file,
        'sheets': sheets
    })

def display_data(request, file_id, sheet_name):
    excel_file = get_object_or_404(ExcelFile, id=file_id)
    rows = ExcelSheetData.objects.filter(excel_file=excel_file, sheet_name=sheet_name)
    
    # Get columns from the first row if it exists
    columns = []
    if rows.exists():
        columns = rows.first().row_data.keys()
        
    return render(request, 'excel/display_data.html', {
        'excel_file': excel_file,
        'sheet_name': sheet_name,
        'rows': rows,
        'columns': columns
    })
