from django.db import models
from tables.models import Table


class Bill(models.Model):
    STATUS_CHOICES = [
        ('NOT_GENERATED', 'Not Generated'),
        ('PENDING', 'Pending Payment'),
        ('PAID', 'Paid'),
    ]

    table = models.OneToOneField(Table, on_delete=models.CASCADE)
    total_amount = models.DecimalField(max_digits=10, decimal_places=2)
    tax_percent = models.IntegerField(default=5)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES)

    def final_amount(self):
        return self.total_amount + (self.total_amount * self.tax_percent / 100)

    def __str__(self):
        return f"Bill - Table {self.table.table_number}"

