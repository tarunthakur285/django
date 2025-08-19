from django.urls import path
from .views import product_list
from .views import user_profile
from .views import home, about
urlpatterns = [
    path('products/', product_list, name='product_list'),
    path('user/',user_profile, name='user_profile'),
    path('home/', home, name='home'),
    path('about/', about, name='about'),
]
