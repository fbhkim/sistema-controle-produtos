from django.urls import path
from . import views

urlpatterns = [
    path('', views.produto_list, name='produto_list'),
    path('produto/novo/', views.ProdutoCreateView.as_view(), name='produto_create'),
    path('produto/<int:pk>/editar/', views.ProdutoUpdateView.as_view(), name='produto_update'),
    path('produto/<int:pk>/excluir/', views.ProdutoDeleteView.as_view(), name='produto_delete'),
]