from django.urls import path
from . import views

app_name = 'orders'
urlpatterns = [
    path('', views.index, name='index'),
    path('add/', views.create_order, name='add'),
    path('<int:pk>/', views.detail_order, name='detail'),
    path('delete/<int:pk>/', views.delete_order, name='delete'),
]
