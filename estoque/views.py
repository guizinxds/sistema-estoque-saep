from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.utils.dateparse import parse_datetime
from django.contrib import messages
from .models import Produto, Movimentacao
from .forms import ProdutoForm, MovimentacaoForm
from django.db.models import Q
from django.db.models import F


@login_required
def home(request):
    produtos_baixo_estoque = Produto.objects.filter(quantidade__lt=F('quantidade_minima'))
    return render(request, 'home.html', {'produtos_baixo_estoque': produtos_baixo_estoque})

@login_required
def produto_list(request):
    termo = request.GET.get('q', '')
    produtos = Produto.objects.all()

    if termo:
        produtos = produtos.filter(
            Q(nome__icontains=termo) | Q(codigo__icontains=termo)
        )
    return render(request, 'produto_list.html', {'produtos': produtos})

@login_required
def produto_create(request):
    form = ProdutoForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect('produto_list')
    return render(request, 'produto_form.html', {'form': form, 'titulo': 'Novo Produto'})

@login_required
def produto_update(request, id):
    produto = get_object_or_404(Produto, id=id)
    form = ProdutoForm(request.POST or None, instance=produto)
    if form.is_valid():
        form.save()
        return redirect('produto_list')
    return render(request, 'produto_form.html', {'form': form, 'titulo': 'Editar Produto'})

@login_required 
def produto_delete(request, id):
    produto = get_object_or_404(Produto, id=id)
    if request.method == 'POST':
        produto.delete()
        return redirect('produto_list')
    return render(request, 'produto_confirm_delete.html', {'produto': produto})

@login_required
def gestao_estoque(request):
    produtos = Produto.objects.all().order_by('nome')
    
    if request.method == 'POST':
        try:
            # Pegando os dados
            produto_id = request.POST.get('produto')
            tipo = request.POST.get('tipo')
            qtd = int(request.POST.get('quantidade'))
            data_texto = request.POST.get('data')
            

            print(f"--- TENTATIVA DE MOVIMENTACAO: {tipo} qtd={qtd} ---")

            produto = get_object_or_404(Produto, id=produto_id)
            
            
            if tipo == 'SAIDA':
                if produto.quantidade < qtd:
                    messages.error(request, f'Erro: Estoque insuficiente! Você tem {produto.quantidade} e tentou tirar {qtd}.')
                    return redirect('gestao_estoque')
                
                produto.quantidade -= qtd
                # Alerta
                if produto.quantidade < produto.quantidade_minima:
                    messages.warning(request, f'ALERTA: Estoque de {produto.nome} ficou baixo!')
            
            else: 
                produto.quantidade += qtd

            produto.save()
            
            Movimentacao.objects.create(
                produto=produto, 
                tipo=tipo, 
                quantidade=qtd, 
                data=parse_datetime(data_texto), 
                usuario=request.user
            )
            
            messages.success(request, f'Sucesso! {tipo} registrada.')
            return redirect('gestao_estoque')

        except Exception as e:
            print(f"ERRO NO SERVIDOR: {e}")
            messages.error(request, f'Erro ao registrar: {e}')
    
    return render(request, 'gestao_estoque.html', {'produtos': produtos})