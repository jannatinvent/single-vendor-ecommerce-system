from django.urls import path
from .views import add_to_cart
from .views import add_to_cart, cart_detail
from .views import add_to_cart, cart_detail, update_cart

app_name = 'cart'

urlpatterns = [
    path('', cart_detail, name='detail'),
    path('add/<int:product_id>/', add_to_cart, name='add'),
    path('update/<int:product_id>/', update_cart, name='update'),
]
