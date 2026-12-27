import csv
from django.contrib import admin, messages
from django.db.models import Count
from django.http import HttpResponse
from django.urls import reverse
from django.utils.html import format_html

from .models import (
    AvaliacaoProduto,
    Categoria,
    ItemPedido,
    NewsletterInscricao,
    Pedido,
    Produto,
    ProdutoImagem,
)

admin.site.site_header = 'Andrômeda Studio 3D'
admin.site.site_title = 'Admin • Andrômeda Studio'
admin.site.index_title = 'Painel de Controle & Produção 3D'


class ProdutoImagemInline(admin.TabularInline):
    model = ProdutoImagem
    extra = 1
    fields = ('preview_inline', 'imagem_static', 'upload_imagem', 'legenda', 'ordem')
    readonly_fields = ('preview_inline',)

    @admin.display(description='Prévia')
    def preview_inline(self, obj):
        if obj and (obj.imagem_static or obj.upload_imagem):
            return format_html(
                '<img src="{}" style="width:52px;height:52px;object-fit:cover;border-radius:8px;border:1px solid rgba(168,85,247,0.4);" />',
                obj.url_imagem,
            )
        return '—'


class AvaliacaoProdutoInline(admin.TabularInline):
    model = AvaliacaoProduto
    extra = 0
    fields = ('autor', 'nota', 'comentario', 'data_exibicao', 'verificada')


@admin.register(Categoria)
class CategoriaAdmin(admin.ModelAdmin):
    list_display = ('icone_visual', 'nome', 'slug', 'qtd_produtos_badge', 'ordem')
    list_display_links = ('nome',)
    list_editable = ('ordem',)
    search_fields = ('nome', 'descricao')
    prepopulated_fields = {'slug': ('nome',)}
    ordering = ('ordem', 'nome')

    def get_queryset(self, request):
        return super().get_queryset(request).annotate(_qtd_produtos=Count('produtos'))

    @admin.display(description='Ícone')
    def icone_visual(self, obj):
        return format_html(
            '<span class="adm-cat-icon"><i class="{}"></i></span>',
            obj.icone or 'fa-solid fa-cube',
        )

    @admin.display(description='Produtos', ordering='_qtd_produtos')
    def qtd_produtos_badge(self, obj):
        url = f"{reverse('admin:Ecommerce_produto_changelist')}?categoria__id__exact={obj.id}"
        return format_html(
            '<a href="{}" class="adm-pill adm-pill-roxo">{} modelos →</a>',
            url,
            obj._qtd_produtos,
        )


@admin.register(Produto)
class ProdutoAdmin(admin.ModelAdmin):
    list_display = (
        'miniatura',
        'nome_e_franquia',
        'sku',
        'categoria',
        'preco',
        'avaliacao_badge',
        'destaque_novidade',
        'recem_lancado',
        'ativo',
        'link_ver_loja',
    )
    list_display_links = ('miniatura', 'nome_e_franquia')
    list_filter = ('ativo', 'destaque_novidade', 'categoria', 'tema_vitrine', 'tipo_peca')
    search_fields = ('nome', 'sku', 'franquia', 'descricao_curta')
    prepopulated_fields = {'slug': ('nome',)}
    list_editable = ('preco', 'destaque_novidade', 'recem_lancado', 'ativo')
    list_per_page = 20
    save_on_top = True
    readonly_fields = ('preview_grande', 'criado_em')
    inlines = [ProdutoImagemInline, AvaliacaoProdutoInline]
    actions = [
        'marcar_destaque',
        'remover_destaque',
        'ativar_produtos',
        'desativar_produtos',
        'exportar_produtos_csv',
    ]

    fieldsets = (
        (
            'Identificação & Universo',
            {
                'fields': (
                    ('nome', 'slug'),
                    ('sku', 'badge'),
                    ('categoria', 'franquia'),
                    ('tema_vitrine', 'subtema', 'tipo_peca'),
                )
            },
        ),
        (
            'Preços & Visibilidade',
            {
                'fields': (
                    ('preco', 'desconto_percentual'),
                    ('destaque_novidade', 'recem_lancado', 'ativo'),
                    ('nota_media', 'total_avaliacoes'),
                )
            },
        ),
        (
            'Imagem Principal',
            {
                'fields': (
                    'preview_grande',
                    ('imagem_static', 'upload_imagem'),
                )
            },
        ),
        (
            'Conteúdo & Diferenciais',
            {
                'fields': (
                    'descricao_curta',
                    'descricao',
                    'destaques_lista',
                )
            },
        ),
        (
            'Ficha Técnica de Impressão 3D',
            {
                'fields': (
                    ('tipo_impressao', 'impressora'),
                    ('material', 'tinta_usada'),
                    ('dimensoes', 'peso_estimado', 'prazo_producao'),
                    'criado_em',
                ),
            },
        ),
    )

    @admin.display(description='Foto')
    def miniatura(self, obj):
        return format_html(
            '<img src="{}" alt="{}" class="adm-thumb" />',
            obj.url_imagem,
            obj.nome,
        )

    @admin.display(description='Pré-visualização Atual')
    def preview_grande(self, obj):
        if obj and obj.pk:
            return format_html(
                '<img src="{}" alt="{}" style="max-width:220px;border-radius:14px;border:2px solid rgba(168,85,247,0.45);box-shadow:0 8px 24px rgba(0,0,0,0.25);" />',
                obj.url_imagem,
                obj.nome,
            )
        return 'Salve o produto para visualizar a imagem.'

    @admin.display(description='Produto / Universo', ordering='nome')
    def nome_e_franquia(self, obj):
        return format_html(
            '<div class="adm-prod-title"><strong>{}</strong><small>{} • {}</small></div>',
            obj.nome,
            obj.franquia,
            obj.badge or 'PADRÃO',
        )

    @admin.display(description='Avaliação', ordering='nota_media')
    def avaliacao_badge(self, obj):
        return format_html(
            '<span class="adm-rating">★ {} <small>({})</small></span>',
            obj.nota_media,
            obj.total_avaliacoes,
        )

    @admin.display(description='Loja')
    def link_ver_loja(self, obj):
        return format_html(
            '<a href="{}" target="_blank" rel="noopener" class="adm-btn-ghost" title="Abrir página na loja">Ver ↗</a>',
            obj.get_absolute_url(),
        )

    def save_model(self, request, obj, form, change):
        if obj.ativo and obj.destaque_novidade:
            outros_em_novidades = Produto.objects.filter(ativo=True, destaque_novidade=True).exclude(pk=obj.pk).count()
            if outros_em_novidades >= 20:
                obj.destaque_novidade = False
                self.message_user(
                    request,
                    'Limite máximo de 20 itens ativos em Novidades já foi atingido. Desmarque outro produto antes de incluir um novo.',
                    messages.WARNING,
                )
        super().save_model(request, obj, form, change)

    @admin.action(description='🔥 Destacar selecionados em Novidades (máx. 20 ativos)')
    def marcar_destaque(self, request, queryset):
        atuais = Produto.objects.filter(ativo=True, destaque_novidade=True).exclude(
            pk__in=queryset.values_list('pk', flat=True)
        ).count()
        vagas = max(0, 20 - atuais)
        pks_permitidos = list(queryset.values_list('pk', flat=True)[:vagas])
        qtd = Produto.objects.filter(pk__in=pks_permitidos).update(destaque_novidade=True)
        total_final = Produto.objects.filter(ativo=True, destaque_novidade=True).count()
        if queryset.count() > vagas:
            self.message_user(
                request,
                f'Limite de 20 itens em Novidades atingido: {qtd} adicionado(s) ({total_final}/20 ativos).',
                messages.WARNING,
            )
        else:
            self.message_user(
                request,
                f'{qtd} produto(s) marcado(s) em Novidades ({total_final}/20 ativos na Home).',
                messages.SUCCESS,
            )

    @admin.action(description='Remover selecionados de Novidades')
    def remover_destaque(self, request, queryset):
        qtd = queryset.update(destaque_novidade=False)
        self.message_user(request, f'{qtd} produto(s) removido(s) de Novidades.', messages.INFO)

    @admin.action(description='✅ Ativar produtos selecionados')
    def ativar_produtos(self, request, queryset):
        qtd = queryset.update(ativo=True)
        self.message_user(request, f'{qtd} produto(s) ativado(s).', messages.SUCCESS)

    @admin.action(description='⏸️ Desativar produtos selecionados')
    def desativar_produtos(self, request, queryset):
        qtd = queryset.update(ativo=False)
        self.message_user(request, f'{qtd} produto(s) desativado(s).', messages.WARNING)

    @admin.action(description='📥 Exportar produtos selecionados (CSV)')
    def exportar_produtos_csv(self, request, queryset):
        response = HttpResponse(content_type='text/csv; charset=utf-8-sig')
        response['Content-Disposition'] = 'attachment; filename="produtos_andromeda.csv"'
        writer = csv.writer(response, delimiter=';')
        writer.writerow(['SKU', 'Nome', 'Categoria', 'Franquia', 'Preço (R$)', 'Nota', 'Ativo'])
        for p in queryset.select_related('categoria'):
            writer.writerow([p.sku, p.nome, p.categoria.nome, p.franquia, p.preco, p.nota_media, 'Sim' if p.ativo else 'Não'])
        return response


class ItemPedidoInline(admin.TabularInline):
    model = ItemPedido
    extra = 0
    fields = ('nome_produto', 'escala', 'acabamento', 'quantidade', 'preco_unitario', 'subtotal_item')
    readonly_fields = ('subtotal_item',)

    @admin.display(description='Subtotal')
    def subtotal_item(self, obj):
        if obj and obj.pk:
            return f'R$ {obj.subtotal:.2f}'.replace('.', ',')
        return '—'


@admin.register(Pedido)
class PedidoAdmin(admin.ModelAdmin):
    list_display = (
        'codigo_badge',
        'cliente_info',
        'pagamento_badge',
        'qtd_pecas',
        'total_formatado',
        'status_badge',
        'status',
        'criado_em',
    )
    list_display_links = ('codigo_badge', 'cliente_info')
    list_filter = ('status', 'forma_pagamento', 'criado_em')
    search_fields = ('codigo', 'nome_cliente', 'email', 'telefone', 'cep', 'cidade_uf')
    list_editable = ('status',)
    date_hierarchy = 'criado_em'
    readonly_fields = ('criado_em',)
    save_on_top = True
    inlines = [ItemPedidoInline]
    actions = [
        'mover_para_producao',
        'mover_para_enviado',
        'mover_para_concluido',
        'exportar_pedidos_csv',
    ]

    fieldsets = (
        (
            'Identificação & Status na Esteira 3D',
            {
                'fields': (
                    ('codigo', 'status', 'forma_pagamento'),
                    'criado_em',
                )
            },
        ),
        (
            'Dados do Cliente & Entrega',
            {
                'fields': (
                    ('nome_cliente', 'email', 'telefone'),
                    ('cep', 'cidade_uf'),
                    'endereco',
                    'observacoes',
                )
            },
        ),
        (
            'Valores do Pedido',
            {
                'fields': (
                    ('subtotal', 'desconto', 'frete', 'total'),
                )
            },
        ),
    )

    def get_queryset(self, request):
        return super().get_queryset(request).prefetch_related('itens')

    @admin.display(description='Código', ordering='codigo')
    def codigo_badge(self, obj):
        return format_html('<span class="adm-code">#{}</span>', obj.codigo)

    @admin.display(description='Cliente', ordering='nome_cliente')
    def cliente_info(self, obj):
        return format_html(
            '<div class="adm-prod-title"><strong>{}</strong><small>{} • {}</small></div>',
            obj.nome_cliente,
            obj.cidade_uf,
            obj.telefone,
        )

    @admin.display(description='Pagamento', ordering='forma_pagamento')
    def pagamento_badge(self, obj):
        mapa = {
            'pix': ('Pix 5% OFF', 'adm-pill-verde'),
            'cartao': ('Cartão 10x', 'adm-pill-roxo'),
            'boleto': ('Boleto', 'adm-pill-laranja'),
        }
        texto, classe = mapa.get(obj.forma_pagamento, (obj.forma_pagamento, 'adm-pill-cinza'))
        return format_html('<span class="adm-pill {}">{}</span>', classe, texto)

    @admin.display(description='Peças')
    def qtd_pecas(self, obj):
        total = sum(i.quantidade for i in obj.itens.all())
        return f'{total} un.'

    @admin.display(description='Total', ordering='total')
    def total_formatado(self, obj):
        valor = f'R$ {obj.total:.2f}'.replace('.', ',')
        return format_html('<strong class="adm-price">{}</strong>', valor)

    @admin.display(description='Etapa Visual', ordering='status')
    def status_badge(self, obj):
        mapa = {
            'recebido': ('Recebido', 'adm-pill-roxo'),
            'producao': ('Impressão 3D', 'adm-pill-laranja'),
            'enviado': ('Enviado', 'adm-pill-azul'),
            'concluido': ('Entregue', 'adm-pill-verde'),
        }
        texto, classe = mapa.get(obj.status, (obj.get_status_display(), 'adm-pill-cinza'))
        return format_html('<span class="adm-pill {}">{}</span>', classe, texto)

    @admin.action(description='🖨️ Mover para "Em Impressão 3D & Pintura"')
    def mover_para_producao(self, request, queryset):
        qtd = queryset.update(status='producao')
        self.message_user(request, f'{qtd} pedido(s) movido(s) para Impressão 3D & Pintura.', messages.SUCCESS)

    @admin.action(description='🚚 Mover para "Enviado"')
    def mover_para_enviado(self, request, queryset):
        qtd = queryset.update(status='enviado')
        self.message_user(request, f'{qtd} pedido(s) marcado(s) como Enviado.', messages.SUCCESS)

    @admin.action(description='✅ Mover para "Entregue"')
    def mover_para_concluido(self, request, queryset):
        qtd = queryset.update(status='concluido')
        self.message_user(request, f'{qtd} pedido(s) concluído(s)!', messages.SUCCESS)

    @admin.action(description='📥 Exportar pedidos selecionados (CSV)')
    def exportar_pedidos_csv(self, request, queryset):
        response = HttpResponse(content_type='text/csv; charset=utf-8-sig')
        response['Content-Disposition'] = 'attachment; filename="pedidos_andromeda.csv"'
        writer = csv.writer(response, delimiter=';')
        writer.writerow(['Código', 'Cliente', 'E-mail', 'Cidade/UF', 'Pagamento', 'Status', 'Total (R$)', 'Data'])
        for p in queryset:
            writer.writerow([
                p.codigo,
                p.nome_cliente,
                p.email,
                p.cidade_uf,
                p.get_forma_pagamento_display(),
                p.get_status_display(),
                p.total,
                p.criado_em.strftime('%d/%m/%Y %H:%M'),
            ])
        return response


@admin.register(AvaliacaoProduto)
class AvaliacaoProdutoAdmin(admin.ModelAdmin):
    list_display = ('autor', 'produto', 'estrelas_badge', 'comentario_curto', 'verificada', 'data_exibicao', 'criado_em')
    list_filter = ('nota', 'verificada', 'criado_em')
    search_fields = ('autor', 'comentario', 'produto__nome')
    list_editable = ('verificada',)

    @admin.display(description='Nota', ordering='nota')
    def estrelas_badge(self, obj):
        return format_html('<span class="adm-rating">{}</span>', obj.estrelas_texto)

    @admin.display(description='Comentário')
    def comentario_curto(self, obj):
        texto = obj.comentario
        return texto[:75] + '…' if len(texto) > 75 else texto


@admin.register(NewsletterInscricao)
class NewsletterInscricaoAdmin(admin.ModelAdmin):
    list_display = ('email', 'criado_em')
    search_fields = ('email',)
    actions = ['exportar_emails_csv']

    @admin.action(description='📥 Exportar e-mails (CSV)')
    def exportar_emails_csv(self, request, queryset):
        response = HttpResponse(content_type='text/csv; charset=utf-8-sig')
        response['Content-Disposition'] = 'attachment; filename="newsletter_andromeda.csv"'
        writer = csv.writer(response, delimiter=';')
        writer.writerow(['E-mail', 'Inscrito em'])
        for n in queryset:
            writer.writerow([n.email, n.criado_em.strftime('%d/%m/%Y %H:%M')])
        return response
