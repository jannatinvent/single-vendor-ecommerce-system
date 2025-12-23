from django.urls import path
from .views import checkout, order_success, my_orders  # import my_orders directly

app_name = 'orders'

urlpatterns = [
    path('checkout/', checkout, name='checkout'),
    path('success/', order_success, name='success'),
    path('my/', my_orders, name='my_orders'),  # use my_orders directly
]
