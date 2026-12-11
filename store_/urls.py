from django.urls import path
from django.urls import include
from rest_framework.routers import DefaultRouter
from . import views

router = DefaultRouter()
router.register('product', views.ProductViewSet)
router.register('collections', views.CollectionsViewSet)

urlpatterns = [
    path('', include(router.urls)),
    # path('product/', views.ProductList.as_view()),
    # path('collections/', views.Collections.as_view()),
    # path('product/<int:pk>', views.ProductDetail.as_view()),
    # path('collections/<int:pk>', views.collection_detail, name='collection_deail'),
]