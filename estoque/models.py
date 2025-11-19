from django.db import models
from django.contrib.auth.models import User
import uuid

def gerar_codigo():
    return str(uuid.uuid4()).split('-')[0].upper()

class Produto(models.Model):
    codigo = models.CharField(max_length=50, unique=True, default=gerar_codigo, editable=False) 
    nome = models.CharField(max_length=100)
    fabricante = models.CharField(max_length=100)
    especificacoes = models.TextField(verbose_name="Especificações Técnicas") 
    preco = models.DecimalField(max_digits=10, decimal_places=2)
    
    quantidade = models.IntegerField(default=0, verbose_name="Quantidade em Estoque")
    quantidade_minima = models.IntegerField(default=5, verbose_name="Estoque Mínimo (Alerta)") 

    def __str__(self):
        return self.nome

class Movimentacao(models.Model):
    TIPO_CHOICES = [
        ('ENTRADA', 'Entrada'),
        ('SAIDA', 'Saída'),
    ]
    produto = models.ForeignKey(Produto, on_delete=models.CASCADE)
    tipo = models.CharField(max_length=10, choices=TIPO_CHOICES)
    quantidade = models.IntegerField()
    data = models.DateTimeField()
    usuario = models.ForeignKey(User, on_delete=models.CASCADE)
    criado_em = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.tipo} - {self.produto.nome}"