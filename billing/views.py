from django.shortcuts import render
from rest_framework import viewsets
from .models import Bill
from .serializers import BillSerializer
from django.http import HttpResponse
from .pdf_utils import generate_bill_pdf
from orders.models import OrderItem

# Create your views here.

class BillViewSet(viewsets.ModelViewSet):
    queryset = Bill.objects.all()
    serializer_class = BillSerializer
    
def bill_list(request):
    bills = Bill.objects.all()
    return render(request, 'bill.html', {'bills': bills})


def bill_pdf(request, bill_id):
    bill = Bill.objects.get(id=bill_id)
    order_items = OrderItem.objects.filter(order__table=bill.table)

    file_path = f"bill_{bill.id}.pdf"
    generate_bill_pdf(bill, order_items, file_path)

    with open(file_path, 'rb') as pdf:
        response = HttpResponse(pdf.read(), content_type='application/pdf')
        response['Content-Disposition'] = 'inline; filename=bill.pdf'
        return response