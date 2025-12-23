from django.urls import path
from . import views  # make sure this line exists

app_name = 'products'

urlpatterns = [
    path('', views.product_list, name='list'),
    path('<int:id>/', views.product_detail, name='product_detail'),
]
