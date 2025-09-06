from django.shortcuts import render, redirect, get_object_or_404
from .models import Customer
from .forms import CustomerForm

def index(request):
    customers = Customer.objects.all()
    return render(request, 'customers/index.html', {'customers': customers})

def create_customer(request):
    if request.method == 'POST':
        form = CustomerForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('customers:index')
    else:
        form = CustomerForm()
    return render(request, 'customers/form.html', {'form': form})

def edit_customer(request, pk):
    obj = get_object_or_404(Customer, pk=pk)
    if request.method == 'POST':
        form = CustomerForm(request.POST, instance=obj)
        if form.is_valid():
            form.save()
            return redirect('customers:index')
    else:
        form = CustomerForm(instance=obj)
    return render(request, 'customers/form.html', {'form': form})

def delete_customer(request, pk):
    obj = get_object_or_404(Customer, pk=pk)
    if request.method == 'POST':
        obj.delete()
        return redirect('customers:index')
    return render(request, 'customers/confirm_delete.html', {'object': obj})
