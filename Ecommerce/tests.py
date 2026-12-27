from django.contrib.auth.models import User
from django.core.management import call_command
from django.test import TestCase
from django.urls import reverse
from django.utils.html import escape

from .models import AvaliacaoProduto, NewsletterInscricao, Pedido, Produto


class LojaEcommerceTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        call_command('popular_loja')

    def test_12_produtos_cadastrados_e_paginas_dinamicas(self):
        produtos = list(Produto.objects.filter(ativo=True))
        self.assertGreaterEqual(len(produtos), 52)

        for prod in produtos:
            resp = self.client.get(prod.get_absolute_url())
            self.assertEqual(resp.status_code, 200, f'Falha ao abrir {prod.slug}')
            self.assertContains(resp, escape(prod.nome))
            self.assertContains(resp, prod.sku)

    def test_home_catalogo_busca_e_sobre(self):
        # Garante que mesmo com >20 marcados, Novidades exibe no máximo 20
        Produto.objects.all().update(destaque_novidade=True)
        resp_home = self.client.get(reverse('app-ecommerce:pagina_inicial'))
        self.assertEqual(resp_home.status_code, 200)
        self.assertEqual(len(resp_home.context['novidades']), 20)
        self.assertContains(resp_home, 'id="trilha-novidades"')
        self.assertContains(resp_home, 'id="trilha-recentes"')
        self.assertContains(resp_home, 'id="trilha-populares"')
        self.assertContains(resp_home, 'id="trilha-avaliados"')
        self.assertEqual(self.client.get(reverse('app-ecommerce:sobre_ajuda')).status_code, 200)

        resp_cat = self.client.get(reverse('app-ecommerce:catalogo'), {'q': 'Kratos'})
        self.assertEqual(resp_cat.status_code, 200)
        self.assertContains(resp_cat, 'Kratos')

        resp_redir = self.client.get(reverse('app-ecommerce:pagina_produto'))
        self.assertEqual(resp_redir.status_code, 302)

    def test_fluxo_carrinho_ajax_e_checkout_completo(self):
        produto = Produto.objects.first()

        # Adição via AJAX
        resp_ajax = self.client.post(
            reverse('app-ecommerce:adicionar_carrinho', kwargs={'slug': produto.slug}),
            {'escala_cod': '1_4', 'acabamento_cod': 'premium_led', 'quantidade': 2},
            HTTP_X_REQUESTED_WITH='XMLHttpRequest',
        )
        self.assertEqual(resp_ajax.status_code, 200)
        self.assertEqual(resp_ajax.json()['total_itens'], 2)

        # Visualizar carrinho
        resp_cart = self.client.get(reverse('app-ecommerce:ver_carrinho'))
        self.assertEqual(resp_cart.status_code, 200)
        self.assertContains(resp_cart, escape(produto.nome))

        # Checkout criando pedido
        resp_checkout = self.client.post(
            reverse('app-ecommerce:checkout'),
            {
                'nome_cliente': 'Cliente Teste',
                'email': 'teste@andromeda.com',
                'telefone': '11999999999',
                'cep': '01310-100',
                'endereco': 'Av. Paulista, 1000',
                'cidade_uf': 'São Paulo / SP',
                'forma_pagamento': 'pix',
                'observacoes': 'Pintura detalhada',
            },
        )
        self.assertEqual(resp_checkout.status_code, 302)
        pedido = Pedido.objects.first()
        self.assertIsNotNone(pedido)
        self.assertEqual(pedido.itens.count(), 1)

        # Página de confirmação e consulta de pedidos
        self.assertEqual(
            self.client.get(reverse('app-ecommerce:confirmacao_pedido', kwargs={'codigo': pedido.codigo})).status_code,
            200,
        )
        resp_consulta = self.client.get(reverse('app-ecommerce:consultar_pedidos'), {'busca': pedido.codigo})
        self.assertContains(resp_consulta, pedido.codigo)

    def test_avaliacao_e_newsletter(self):
        produto = Produto.objects.first()
        antes = AvaliacaoProduto.objects.filter(produto=produto).count()
        self.client.post(
            reverse('app-ecommerce:avaliar_produto', kwargs={'slug': produto.slug}),
            {'autor': 'Visitante', 'nota': 5, 'comentario': 'Excelente escultura!'},
        )
        self.assertEqual(AvaliacaoProduto.objects.filter(produto=produto).count(), antes + 1)

        self.client.post(reverse('app-ecommerce:assinar_newsletter'), {'email': 'vip@andromeda.com'})
        self.assertTrue(NewsletterInscricao.objects.filter(email='vip@andromeda.com').exists())


    def test_painel_admin_customizado_e_listagens(self):
        # Tela de login customizada
        resp_login = self.client.get('/admin/login/')
        self.assertEqual(resp_login.status_code, 200)
        self.assertContains(resp_login, 'adm-login-card')

        # Dashboard e listagens autenticadas
        admin_user = User.objects.create_superuser(username='admin_test', email='a@a.com', password='123')
        self.client.force_login(admin_user)

        rotas_admin = [
            '/admin/',
            '/admin/Ecommerce/produto/',
            f'/admin/Ecommerce/produto/{Produto.objects.first().pk}/change/',
            '/admin/Ecommerce/pedido/',
            f'/admin/Ecommerce/pedido/{Pedido.objects.first().pk}/change/',
            '/admin/Ecommerce/categoria/',
            '/admin/Ecommerce/avaliacaoproduto/',
            '/admin/Ecommerce/newsletterinscricao/',
        ]
        for rota in rotas_admin:
            resp = self.client.get(rota)
            self.assertEqual(resp.status_code, 200, f'Falha na rota admin {rota}')

        resp_dash = self.client.get('/admin/')
        self.assertContains(resp_dash, 'Esteira de Produção')
        self.assertContains(resp_dash, 'Vitrine Visual de Produtos')
