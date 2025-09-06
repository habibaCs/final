from django.shortcuts import render
from menu.models import Item
from orders.models import Order
from customers.models import Customer
from django.utils.timezone import now, timedelta

def dashboard(request):
    total_items = Item.objects.count()
    total_orders = Order.objects.count()
    total_customers = Customer.objects.count()
    total_revenue = sum(order.total_price() for order in Order.objects.all())

    # Last 7 days stats
    days, order_counts, revenue_counts = [], [], []
    for i in range(6, -1, -1):
        day = now().date() - timedelta(days=i)
        orders = Order.objects.filter(created_at__date=day)
        days.append(day.strftime("%b %d"))
        order_counts.append(orders.count())
        revenue_counts.append(sum(o.total_price() for o in orders))

    return render(request, "dashboard.html", {
        "total_items": total_items,
        "total_orders": total_orders,
        "total_customers": total_customers,
        "total_revenue": total_revenue,
        "days": list(days),
        "order_counts": list(order_counts),
        "revenue_counts": list(revenue_counts),
    })
