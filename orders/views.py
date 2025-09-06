from django.shortcuts import render, redirect, get_object_or_404
from .models import Order, OrderItem
from menu.models import Item
from .forms import OrderForm, OrderItemFormSet

def index(request):
    orders = Order.objects.all().order_by('-created_at')
    return render(request, 'orders/index.html', {'orders': orders})

def create_order(request):
    if request.method == 'POST':
        form = OrderForm(request.POST)
        formset = OrderItemFormSet(request.POST)
        if form.is_valid() and formset.is_valid():
            order = form.save()
            instances = formset.save(commit=False)
            for inst in instances:
                inst.order = order
                inst.save()
            return redirect('orders:index')
    else:
        form = OrderForm()
        formset = OrderItemFormSet()
    return render(request, 'orders/form.html', {'form': form, 'formset': formset})

def detail_order(request, pk):
    order = get_object_or_404(Order, pk=pk)
    return render(request, 'orders/detail.html', {'order': order})

def delete_order(request, pk):
    order = get_object_or_404(Order, pk=pk)
    if request.method == 'POST':
        order.delete()
        return redirect('orders:index')
    return render(request, 'orders/confirm_delete.html', {'object': order})
