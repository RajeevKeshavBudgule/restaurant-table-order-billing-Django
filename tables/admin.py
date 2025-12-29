from django.contrib import admin
from .models import Table

# Register your models here.
@admin.register(Table)
class TableAdmin(admin.ModelAdmin):
    list_display = ('table_number', 'seating_capacity', 'status')


