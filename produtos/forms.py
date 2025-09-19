from django import forms
from .models import Produto

class ProdutoForm(forms.ModelForm):
    class Meta:
        model = Produto
        fields = ['nome', 'descricao', 'preco', 'quantidade']
        widgets = {
            'nome': forms.TextInput(attrs={'class': 'form-control'}),
            'descricao': forms.Textarea(attrs={'class': 'form-control', 'rows': 4}),
            'preco': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.01'}),
            'quantidade': forms.NumberInput(attrs={'class': 'form-control'}),
        }
        labels = {
            'nome': 'Nome do Produto',
            'descricao': 'Descrição',
            'preco': 'Preço (R$)',
            'quantidade': 'Quantidade em Estoque',
        }

    def clean_preco(self):
        preco = self.cleaned_data.get('preco')
        if preco and preco <= 0:
            raise forms.ValidationError('O preço deve ser maior que zero.')
        return preco

    def clean_quantidade(self):
        quantidade = self.cleaned_data.get('quantidade')
        if quantidade and quantidade < 0:
            raise forms.ValidationError('A quantidade não pode ser negativa.')
        return quantidade