

from django.shortcuts import render
from .models import Customer, Order, OrderItem

def dashboard(request):
    return render(request, 'sales/dashboard.html', {
        'customers': Customer.objects.all().order_by('customer_id'),
        'orders': Order.objects.select_related('customer').order_by('order_id'),
        'items': OrderItem.objects.select_related('order').order_by('item_id'),
    })# Create your views here.
