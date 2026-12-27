from django.urls import path
from . import views

app_name = 'app-ecommerce'

urlpatterns = [
    path('', views.pagina_inicial, name='pagina_inicial'),
    path('catalogo/', views.catalogo, name='catalogo'),
    path('produto/', views.pagina_produto, name='pagina_produto'),
    path('produto/<slug:slug>/', views.detalhe_produto, name='detalhe_produto'),
    path('produto/<slug:slug>/avaliar/', views.avaliar_produto, name='avaliar_produto'),
    path('carrinho/', views.ver_carrinho, name='ver_carrinho'),
    path('carrinho/adicionar/<slug:slug>/', views.adicionar_carrinho, name='adicionar_carrinho'),
    path('carrinho/atualizar/', views.atualizar_carrinho, name='atualizar_carrinho'),
    path('checkout/', views.checkout, name='checkout'),
    path('pedido/<str:codigo>/', views.confirmacao_pedido, name='confirmacao_pedido'),
    path('pedidos/', views.consultar_pedidos, name='consultar_pedidos'),
    path('sobre/', views.sobre_ajuda, name='sobre_ajuda'),
    path('newsletter/assinar/', views.assinar_newsletter, name='assinar_newsletter'),
]
