from django.urls import path
from . import views

urlpatterns = [
    path('product/', views.product_list),
    path('collections/', views.collections),
    path('product/<int:id>', views.product_detail),
    path('collections/<int:pk>', views.collection_detail, name='collection_deail'),
]