from django.shortcuts import render, get_object_or_404, redirect
from .models import Item
from .forms import ItemForm

def index(request):
    items = Item.objects.all()
    return render(request, 'menu/index.html', {'items': items})

def create_item(request):
    if request.method == 'POST':
        form = ItemForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('menu:index')
    else:
        form = ItemForm()
    return render(request, 'menu/form.html', {'form': form, 'title': 'Add Item'})

def edit_item(request, pk):
    item = get_object_or_404(Item, pk=pk)
    if request.method == 'POST':
        form = ItemForm(request.POST, instance=item)
        if form.is_valid():
            form.save()
            return redirect('menu:index')
    else:
        form = ItemForm(instance=item)
    return render(request, 'menu/form.html', {'form': form, 'title': 'Edit Item'})

def delete_item(request, pk):
    item = get_object_or_404(Item, pk=pk)
    if request.method == 'POST':
        item.delete()
        return redirect('menu:index')
    return render(request, 'menu/confirm_delete.html', {'object': item})
