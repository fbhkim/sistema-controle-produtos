from rest_framework import serializers
from .models import Produto

class ProdutoSerializer(serializers.ModelSerializer):
    usuario = serializers.StringRelatedField()
    
    class Meta:
        model = Produto
        fields = ['id', 'nome', 'descricao', 'preco', 'quantidade', 'data_criacao', 'usuario']