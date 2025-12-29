from django.shortcuts import render
from rest_framework import viewsets
from .models import Table
from .serializers import TableSerializer

# Create your views here.

class TableViewSet(viewsets.ModelViewSet):
    queryset = Table.objects.all()
    serializer_class = TableSerializer
    
def table_list(request):
    tables = Table.objects.all()
    return render(request, 'tables.html', {'tables': tables})


