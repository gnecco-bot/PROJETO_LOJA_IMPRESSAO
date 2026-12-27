from decimal import Decimal
from django.core.validators import FileExtensionValidator
from django.db import models
from django.templatetags.static import static
from django.urls import reverse

VALIDADOR_IMAGEM = FileExtensionValidator(allowed_extensions=['jpg', 'jpeg', 'png', 'webp', 'gif'])


class Categoria(models.Model):
    nome = models.CharField('Nome', max_length=80)
    slug = models.SlugField('Slug', max_length=90, unique=True)
    descricao = models.CharField('Descrição curta', max_length=200, blank=True)
    icone = models.CharField('Ícone (FontAwesome ou Emoji)', max_length=50, default='fa-solid fa-cube')
    ordem = models.PositiveSmallIntegerField('Ordem', default=0)

    class Meta:
        verbose_name = 'Categoria'
        verbose_name_plural = 'Categorias'
        ordering = ['ordem', 'nome']

    def __str__(self):
        return self.nome


class Produto(models.Model):
    TEMA_CHOICES = [
        ('games', 'Games 3D'),
        ('comics', 'Comics 3D'),
        ('gabinetes', 'Gabinetes Customizados'),
        ('personalizados', 'Trabalhos Personalizados'),
        ('filmes', 'Filmes & Clássicos'),
    ]

    TIPO_CHOICES = [
        ('figures', 'Figures'),
        ('maquetes', 'Maquetes & Dioramas'),
        ('mascaras', 'Máscaras & Cosplay'),
        ('suportes', 'Suportes & Gabinetes'),
        ('quadros', 'Quadros 3D'),
        ('personalizados', 'Personalizados'),
    ]

    nome = models.CharField('Nome do Produto', max_length=160)
    slug = models.SlugField('Slug (URL)', max_length=180, unique=True)
    sku = models.CharField('Código SKU', max_length=30, unique=True)
    categoria = models.ForeignKey(
        Categoria,
        on_delete=models.PROTECT,
        related_name='produtos',
        verbose_name='Categoria',
    )
    franquia = models.CharField('Franquia / Universo', max_length=80, default='Andrômeda Original')
    tema_vitrine = models.CharField('Vitrine da Home', max_length=20, choices=TEMA_CHOICES, default='games')
    subtema = models.CharField('Subtema (ex: cs, god, lol, marvel, dc)', max_length=30, blank=True)
    tipo_peca = models.CharField('Tipo de Peça', max_length=20, choices=TIPO_CHOICES, default='figures')

    preco = models.DecimalField('Preço Base (R$)', max_digits=10, decimal_places=2)
    desconto_percentual = models.PositiveSmallIntegerField('Desconto (%)', default=15)

    descricao_curta = models.CharField('Resumo curto', max_length=240)
    descricao = models.TextField('Descrição completa')
    destaques_lista = models.TextField(
        'Destaques (um por linha)',
        blank=True,
        help_text='Insira um diferencial por linha para exibir na aba de descrição.',
    )

    imagem_static = models.CharField(
        'Caminho em static/ (ex: img/rockbalboa.webp)',
        max_length=220,
        blank=True,
        default='img/rockbalboa.webp',
    )
    upload_imagem = models.FileField(
        'Upload de Imagem (opcional)',
        upload_to='produtos/',
        blank=True,
        null=True,
        validators=[VALIDADOR_IMAGEM],
    )

    # Especificações técnicas de impressão 3D
    tipo_impressao = models.CharField('Tipo de Impressão', max_length=80, default='FDM (Alta Resolução)')
    material = models.CharField('Material', max_length=80, default='Filamento PLA Premium')
    tinta_usada = models.CharField('Tinta / Acabamento', max_length=120, default='Tinta Acrilex + verniz fosco protetor')
    impressora = models.CharField('Impressora Utilizada', max_length=80, default='Bambu Lab')
    dimensoes = models.CharField('Dimensões Padrão', max_length=60, default='25x23x50cm')
    peso_estimado = models.CharField('Peso Estimado', max_length=40, default='1,2kg')
    prazo_producao = models.CharField('Prazo de Produção', max_length=60, default='5 a 7 dias úteis')

    badge = models.CharField('Selo (ex: NOVO, POPULAR, VIP)', max_length=25, blank=True, default='NOVO')
    destaque_novidade = models.BooleanField('Exibir em Novidades', default=False)
    recem_lancado = models.BooleanField('Exibir em Recém Lançados', default=True)
    nota_media = models.DecimalField('Nota Média', max_digits=2, decimal_places=1, default=Decimal('4.9'))
    total_avaliacoes = models.PositiveIntegerField('Total de Avaliações', default=18)
    ativo = models.BooleanField('Ativo', default=True)
    criado_em = models.DateTimeField('Criado em', auto_now_add=True)

    class Meta:
        verbose_name = 'Produto'
        verbose_name_plural = 'Produtos'
        ordering = ['-destaque_novidade', '-criado_em', 'nome']

    def __str__(self):
        return self.nome

    def get_absolute_url(self):
        return reverse('app-ecommerce:detalhe_produto', kwargs={'slug': self.slug})

    @property
    def url_imagem(self):
        if self.upload_imagem:
            return self.upload_imagem.url
        if self.imagem_static.startswith(('http://', 'https://')):
            return self.imagem_static
        return static(self.imagem_static or 'img/rockbalboa.webp')

    @property
    def preco_antigo(self):
        fator = Decimal(100 - min(self.desconto_percentual, 80)) / Decimal(100)
        if fator <= 0:
            return self.preco
        return (self.preco / fator).quantize(Decimal('0.01'))

    @property
    def preco_pix(self):
        return (self.preco * Decimal('0.95')).quantize(Decimal('0.01'))

    @property
    def parcela_10x(self):
        return (self.preco / Decimal('10')).quantize(Decimal('0.01'))

    @property
    def preco_escala_1_10(self):
        return max(Decimal('59.00'), (self.preco * Decimal('0.60')).quantize(Decimal('1.00')))

    @property
    def preco_escala_1_8(self):
        return max(Decimal('79.00'), (self.preco * Decimal('0.80')).quantize(Decimal('1.00')))

    @property
    def preco_escala_1_6(self):
        return self.preco.quantize(Decimal('1.00'))

    @property
    def preco_escala_1_4(self):
        return (self.preco * Decimal('1.45')).quantize(Decimal('1.00'))

    @property
    def desconto_primer(self):
        return max(Decimal('20.00'), (self.preco * Decimal('0.24')).quantize(Decimal('1.00')))

    @property
    def adicional_premium(self):
        return max(Decimal('30.00'), (self.preco * Decimal('0.18')).quantize(Decimal('1.00')))

    def calcular_preco_variante(self, escala_cod='1_6', acabamento_cod='pintado'):
        mapa_escala = {
            '1_10': self.preco_escala_1_10,
            '1_8': self.preco_escala_1_8,
            '1_6': self.preco,
            '1_4': self.preco_escala_1_4,
        }
        base = mapa_escala.get(escala_cod, self.preco)
        if acabamento_cod == 'primer':
            ajuste = -self.desconto_primer
        elif acabamento_cod == 'premium_led':
            ajuste = self.adicional_premium
        else:
            ajuste = Decimal('0.00')
        return max(Decimal('49.00'), (base + ajuste).quantize(Decimal('0.01')))

    @property
    def destaques_itens(self):
        if not self.destaques_lista:
            return []
        return [linha.strip() for linha in self.destaques_lista.splitlines() if linha.strip()]


class ProdutoImagem(models.Model):
    produto = models.ForeignKey(Produto, on_delete=models.CASCADE, related_name='imagens')
    imagem_static = models.CharField('Caminho em static/', max_length=220, blank=True)
    upload_imagem = models.FileField(
        'Upload de Imagem (opcional)',
        upload_to='produtos/galeria/',
        blank=True,
        null=True,
        validators=[VALIDADOR_IMAGEM],
    )
    legenda = models.CharField('Legenda / Alt', max_length=140, blank=True)
    ordem = models.PositiveSmallIntegerField('Ordem', default=0)

    class Meta:
        verbose_name = 'Imagem do Produto'
        verbose_name_plural = 'Imagens do Produto'
        ordering = ['ordem', 'id']

    def __str__(self):
        return f'{self.produto.nome} — Imagem {self.ordem + 1}'

    @property
    def url_imagem(self):
        if self.upload_imagem:
            return self.upload_imagem.url
        if self.imagem_static.startswith(('http://', 'https://')):
            return self.imagem_static
        return static(self.imagem_static or self.produto.imagem_static)


class AvaliacaoProduto(models.Model):
    produto = models.ForeignKey(Produto, on_delete=models.CASCADE, related_name='avaliacoes')
    autor = models.CharField('Nome do Cliente', max_length=80)
    nota = models.PositiveSmallIntegerField('Nota (1 a 5)', default=5)
    comentario = models.TextField('Comentário')
    data_exibicao = models.CharField('Data exibida', max_length=40, default='Agora mesmo')
    verificada = models.BooleanField('Compra verificada', default=True)
    criado_em = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = 'Avaliação'
        verbose_name_plural = 'Avaliações'
        ordering = ['-criado_em']

    def __str__(self):
        return f'{self.autor} ({self.nota}★) — {self.produto.nome}'

    @property
    def estrelas_texto(self):
        n = max(1, min(5, self.nota))
        return '★' * n + '☆' * (5 - n)


class NewsletterInscricao(models.Model):
    email = models.EmailField('E-mail', unique=True)
    criado_em = models.DateTimeField('Inscrito em', auto_now_add=True)

    class Meta:
        verbose_name = 'Inscrição da Newsletter'
        verbose_name_plural = 'Inscrições da Newsletter'
        ordering = ['-criado_em']

    def __str__(self):
        return self.email


class Pedido(models.Model):
    PAGAMENTO_CHOICES = [
        ('pix', 'Pix (5% OFF)'),
        ('cartao', 'Cartão de Crédito (até 10x sem juros)'),
        ('boleto', 'Boleto Bancário'),
    ]

    STATUS_CHOICES = [
        ('recebido', 'Pedido Recebido'),
        ('producao', 'Em Impressão 3D & Pintura'),
        ('enviado', 'Enviado'),
        ('concluido', 'Entregue'),
    ]

    codigo = models.CharField('Código do Pedido', max_length=20, unique=True)
    nome_cliente = models.CharField('Nome Completo', max_length=120)
    email = models.EmailField('E-mail')
    telefone = models.CharField('WhatsApp / Telefone', max_length=30)
    cep = models.CharField('CEP', max_length=12)
    endereco = models.CharField('Endereço de Entrega', max_length=240)
    cidade_uf = models.CharField('Cidade / UF', max_length=100)
    forma_pagamento = models.CharField('Forma de Pagamento', max_length=20, choices=PAGAMENTO_CHOICES, default='pix')
    observacoes = models.TextField('Observações / Personalização', blank=True)

    subtotal = models.DecimalField('Subtotal', max_digits=10, decimal_places=2, default=Decimal('0.00'))
    desconto = models.DecimalField('Desconto', max_digits=10, decimal_places=2, default=Decimal('0.00'))
    frete = models.DecimalField('Frete', max_digits=10, decimal_places=2, default=Decimal('0.00'))
    total = models.DecimalField('Total Final', max_digits=10, decimal_places=2, default=Decimal('0.00'))

    status = models.CharField('Status', max_length=20, choices=STATUS_CHOICES, default='recebido')
    criado_em = models.DateTimeField('Data do Pedido', auto_now_add=True)

    class Meta:
        verbose_name = 'Pedido'
        verbose_name_plural = 'Pedidos'
        ordering = ['-criado_em']

    def __str__(self):
        return f'Pedido #{self.codigo} — {self.nome_cliente}'


class ItemPedido(models.Model):
    pedido = models.ForeignKey(Pedido, on_delete=models.CASCADE, related_name='itens')
    produto = models.ForeignKey(Produto, on_delete=models.SET_NULL, null=True, blank=True)
    nome_produto = models.CharField('Produto', max_length=160)
    escala = models.CharField('Escala / Tamanho', max_length=80, blank=True)
    acabamento = models.CharField('Acabamento', max_length=100, blank=True)
    quantidade = models.PositiveSmallIntegerField('Quantidade', default=1)
    preco_unitario = models.DecimalField('Preço Unitário', max_digits=10, decimal_places=2)

    class Meta:
        verbose_name = 'Item do Pedido'
        verbose_name_plural = 'Itens do Pedido'

    def __str__(self):
        return f'{self.quantidade}x {self.nome_produto}'

    @property
    def subtotal(self):
        return self.preco_unitario * self.quantidade
