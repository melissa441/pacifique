from django.db import models

class ExcelFile(models.Model):
    file = models.FileField(upload_to='excel_uploads/')
    uploaded_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"File {self.id} uploaded at {self.uploaded_at}"

class ExcelSheetData(models.Model):
    excel_file = models.ForeignKey(ExcelFile, on_delete=models.CASCADE, related_name='data_rows')
    sheet_name = models.CharField(max_length=255)
    row_data = models.JSONField()  # Stores each row as {column_name: value}
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Row in {self.sheet_name} from file {self.excel_file.id}"
