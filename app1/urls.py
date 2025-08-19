from django.urls import path
from .views import product_list

urlpatterns = [
    path('products/', product_list, name='product_list'),
    path('user/',user_profile, name='user_profile'),
]
