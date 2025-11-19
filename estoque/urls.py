from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('login/', auth_views.LoginView.as_view(template_name='login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),

    path('produtos/', views.produto_list, name='produto_list'),
    path('produtos/novo/', views.produto_create, name='produto_create'),
    path('produtos/editar/<int:id>/', views.produto_update, name='produto_update'),
    path('produtos/excluir/<int:id>/', views.produto_delete, name='produto_delete'),
    
    path('gestao/', views.gestao_estoque, name='gestao_estoque'),
]