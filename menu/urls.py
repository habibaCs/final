from django.urls import path
from . import views

app_name = 'menu'
urlpatterns = [
    path('', views.index, name='index'),
    path('add/', views.create_item, name='add'),
    path('edit/<int:pk>/', views.edit_item, name='edit'),
    path('delete/<int:pk>/', views.delete_item, name='delete'),
]
