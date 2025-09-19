from django.urls import path
from .api_views import ProdutoListAPIView

urlpatterns = [
    path('produtos/', ProdutoListAPIView.as_view(), name='api_produto_list'),
]