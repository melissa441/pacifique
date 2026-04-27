from django.urls import path
from . import views

urlpatterns = [
    path('', views.upload_file, name='upload_file'),
    path('select-sheet/<int:file_id>/', views.select_sheet, name='select_sheet'),
    path('display-data/<int:file_id>/<str:sheet_name>/', views.display_data, name='display_data'),
]
