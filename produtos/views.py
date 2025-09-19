from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required, permission_required
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.contrib import messages
from django.views.generic import ListView, CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from django.db.models import Q
from .models import Produto
from .forms import ProdutoForm

@login_required
def produto_list(request):
    produtos = Produto.objects.all()
    
    # Filtro por nome
    search = request.GET.get('search')
    if search:
        produtos = produtos.filter(nome__icontains=search)
    
    # Verificar se o usuário é supervisor
    is_supervisor = request.user.groups.filter(name='Supervisor').exists()
    
    context = {
        'produtos': produtos,
        'search': search,
        'is_supervisor': is_supervisor,
    }
    return render(request, 'produtos/produto_list.html', context)

class ProdutoCreateView(LoginRequiredMixin, CreateView):
    model = Produto
    form_class = ProdutoForm
    template_name = 'produtos/produto_form.html'
    success_url = reverse_lazy('produto_list')

    def form_valid(self, form):
        form.instance.usuario = self.request.user
        messages.success(self.request, 'Produto criado com sucesso!')
        return super().form_valid(form)

    def test_func(self):
        return self.request.user.groups.filter(name__in=['Analista', 'Supervisor']).exists()

class ProdutoUpdateView(LoginRequiredMixin, UserPassesTestMixin, UpdateView):
    model = Produto
    form_class = ProdutoForm
    template_name = 'produtos/produto_form.html'
    success_url = reverse_lazy('produto_list')

    def form_valid(self, form):
        messages.success(self.request, 'Produto atualizado com sucesso!')
        return super().form_valid(form)

    def test_func(self):
        return self.request.user.groups.filter(name='Supervisor').exists()

class ProdutoDeleteView(LoginRequiredMixin, UserPassesTestMixin, DeleteView):
    model = Produto
    template_name = 'produtos/produto_confirm_delete.html'
    success_url = reverse_lazy('produto_list')

    def delete(self, request, *args, **kwargs):
        messages.success(self.request, 'Produto excluído com sucesso!')
        return super().delete(request, *args, **kwargs)

    def test_func(self):
        return self.request.user.groups.filter(name='Supervisor').exists()
