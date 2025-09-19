from django.contrib import admin
from .models import Produto

@admin.register(Produto)
class ProdutoAdmin(admin.ModelAdmin):
    list_display = ['nome', 'preco', 'quantidade', 'usuario', 'data_criacao']
    list_filter = ['data_criacao', 'usuario']
    search_fields = ['nome', 'descricao']
    readonly_fields = ['data_criacao']
    
    def save_model(self, request, obj, form, change):
        if not change:  
            obj.usuario = request.user
        super().save_model(request, obj, form, change)
