from django.shortcuts import render
from rest_framework import viewsets
from .models import Order
from .serializers import OrderSerializer
from django.core.mail import send_mail

# Create your views here.
def notify_kitchen():
    print('New order placed. Notify kitchen')
    
class OrderViewSet(viewsets.ModelViewSet):
    queryset = Order.objects.all()
    serializer_class = OrderSerializer
    
def order_list(request):
    orders = Order.objects.all()
    return render(request, 'orders.html', {'orders': orders})


