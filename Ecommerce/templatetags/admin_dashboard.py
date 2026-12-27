from decimal import Decimal
from django import template
from django.db.models import Avg, Count, Sum

from Ecommerce.models import (
    AvaliacaoProduto,
    Categoria,
    NewsletterInscricao,
    Pedido,
    Produto,
)

register = template.Library()


@register.simple_tag
def obter_metricas_dashboard():
    produtos_qs = Produto.objects.select_related('categoria').all()
    pedidos_qs = Pedido.objects.prefetch_related('itens').all()

    total_produtos = produtos_qs.count()
    produtos_ativos = produtos_qs.filter(ativo=True).count()
    produtos_destaque = produtos_qs.filter(destaque_novidade=True, ativo=True).count()

    agregados_pedidos = pedidos_qs.aggregate(
        receita_total=Sum('total'),
        ticket_medio=Avg('total'),
    )
    receita_total = agregados_pedidos['receita_total'] or Decimal('0.00')
    ticket_medio = (agregados_pedidos['ticket_medio'] or Decimal('0.00')).quantize(Decimal('0.01'))
    total_pedidos = pedidos_qs.count()

    # Esteira de produção 3D por status
    contagem_status = dict(
        pedidos_qs.values_list('status').annotate(total=Count('id'))
    )
    status_meta = [
        ('recebido', 'Pedidos Recebidos', 'Aguardando fatiamento', 'roxo', 'fa-inbox'),
        ('producao', 'Em Impressão 3D & Pintura', 'Na bancada / Bambu Lab', 'laranja', 'fa-cubes'),
        ('enviado', 'Enviados', 'Em trânsito pelos Correios', 'azul', 'fa-truck-fast'),
        ('concluido', 'Entregues', 'Finalizados com sucesso', 'verde', 'fa-circle-check'),
    ]
    esteira = []
    for codigo, titulo, subtitulo, cor, icone in status_meta:
        qtd = contagem_status.get(codigo, 0)
        pct = round((qtd / total_pedidos) * 100) if total_pedidos else 0
        esteira.append({
            'codigo': codigo,
            'titulo': titulo,
            'subtitulo': subtitulo,
            'cor': cor,
            'icone': icone,
            'quantidade': qtd,
            'percentual': pct,
        })

    em_fila_3d = contagem_status.get('recebido', 0) + contagem_status.get('producao', 0)

    # Distribuição por categoria
    categorias_stats = list(
        Categoria.objects.annotate(
            qtd_produtos=Count('produtos'),
            preco_medio=Avg('produtos__preco'),
        ).order_by('-qtd_produtos', 'ordem')
    )
    max_cat = max((c.qtd_produtos for c in categorias_stats), default=1) or 1
    categorias_grafico = [
        {
            'id': c.id,
            'nome': c.nome,
            'slug': c.slug,
            'qtd': c.qtd_produtos,
            'preco_medio': (c.preco_medio or Decimal('0.00')).quantize(Decimal('0.01')),
            'largura_pct': max(8, round((c.qtd_produtos / max_cat) * 100)) if c.qtd_produtos else 0,
        }
        for c in categorias_stats
    ]

    # Distribuição por forma de pagamento
    contagem_pag = dict(
        pedidos_qs.values_list('forma_pagamento').annotate(total=Count('id'))
    )
    pagamentos_grafico = []
    for cod, label, cor in [
        ('pix', 'Pix (5% OFF)', '#10b981'),
        ('cartao', 'Cartão de Crédito', '#8b5cf6'),
        ('boleto', 'Boleto Bancário', '#f59e0b'),
    ]:
        qtd = contagem_pag.get(cod, 0)
        pct = round((qtd / total_pedidos) * 100) if total_pedidos else 0
        pagamentos_grafico.append({
            'codigo': cod,
            'label': label,
            'cor': cor,
            'qtd': qtd,
            'pct': pct,
        })

    total_avaliacoes = AvaliacaoProduto.objects.count()
    nota_geral = (
        AvaliacaoProduto.objects.aggregate(m=Avg('nota'))['m']
        or Decimal('4.9')
    )
    nota_geral = round(float(nota_geral), 1)
    total_newsletter = NewsletterInscricao.objects.count()

    return {
        'receita_total': receita_total,
        'ticket_medio': ticket_medio,
        'total_pedidos': total_pedidos,
        'em_fila_3d': em_fila_3d,
        'total_produtos': total_produtos,
        'produtos_ativos': produtos_ativos,
        'produtos_destaque': produtos_destaque,
        'nota_geral': nota_geral,
        'total_avaliacoes': total_avaliacoes,
        'total_newsletter': total_newsletter,
        'esteira': esteira,
        'categorias_grafico': categorias_grafico,
        'pagamentos_grafico': pagamentos_grafico,
        'pedidos_recentes': pedidos_qs[:8],
        'produtos_lista': produtos_qs[:60],
        'avaliacoes_recentes': AvaliacaoProduto.objects.select_related('produto')[:8],
    }
