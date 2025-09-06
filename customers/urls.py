from django.urls import path
from . import views

app_name = 'customers'
urlpatterns = [
    path('', views.index, name='index'),
    path('add/', views.create_customer, name='add'),
    path('edit/<int:pk>/', views.edit_customer, name='edit'),
    path('delete/<int:pk>/', views.delete_customer, name='delete'),
]
