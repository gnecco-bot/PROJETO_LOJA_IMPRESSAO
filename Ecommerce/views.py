import json
import uuid
from decimal import Decimal
from django.contrib import messages
from django.db.models import Avg, Q, Sum
from django.http import JsonResponse
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST

from .models import (
    AvaliacaoProduto,
    Categoria,
    ItemPedido,
    NewsletterInscricao,
    Pedido,
    Produto,
)

ESCALAS_LABELS = {
    '1_10': 'Escala 1/10 (30 cm)',
    '1_8': 'Escala 1/8 (40 cm)',
    '1_6': 'Escala 1/6 (50 cm)',
    '1_4': 'Escala 1/4 Colecionador (65 cm)',
}

ACABAMENTOS_LABELS = {
    'primer': 'Sem Pintura (Primer Cinza - DIY)',
    'pintado': 'Pintura Feita à Mão (Acrilex + Verniz)',
    'premium_led': 'Pintura Premium + Base LED',
}


def _obter_carrinho_detalhado(request):
    carrinho = request.session.get('carrinho', {})
    itens = []
    subtotal = Decimal('0.00')

    slugs = [dados.get('slug') for dados in carrinho.values() if dados.get('slug')]
    produtos_map = {p.slug: p for p in Produto.objects.filter(slug__in=slugs, ativo=True)}

    chaves_remover = []
    for chave, dados in carrinho.items():
        produto = produtos_map.get(dados.get('slug'))
        if not produto:
            chaves_remover.append(chave)
            continue

        escala_cod = dados.get('escala_cod', '1_6')
        acabamento_cod = dados.get('acabamento_cod', 'pintado')
        qtd = max(1, min(10, int(dados.get('quantidade', 1))))
        preco_unit = produto.calcular_preco_variante(escala_cod, acabamento_cod)
        total_item = preco_unit * qtd
        subtotal += total_item

        itens.append({
            'chave': chave,
            'produto': produto,
            'escala_cod': escala_cod,
            'escala_label': ESCALAS_LABELS.get(escala_cod, 'Escala Padrão'),
            'acabamento_cod': acabamento_cod,
            'acabamento_label': ACABAMENTOS_LABELS.get(acabamento_cod, 'Pintura Feita à Mão'),
            'quantidade': qtd,
            'preco_unitario': preco_unit,
            'subtotal': total_item,
        })

    if chaves_remover:
        for ch in chaves_remover:
            carrinho.pop(ch, None)
        request.session['carrinho'] = carrinho
        request.session.modified = True

    desconto_pix = (subtotal * Decimal('0.05')).quantize(Decimal('0.01'))
    total_pix = subtotal - desconto_pix
    return {
        'itens_carrinho': itens,
        'subtotal_carrinho': subtotal,
        'desconto_pix_carrinho': desconto_pix,
        'total_pix_carrinho': total_pix,
        'parcela_10x_carrinho': (subtotal / Decimal('10')).quantize(Decimal('0.01')) if subtotal else Decimal('0.00'),
    }


def pagina_inicial(request):
    produtos_ativos = list(Produto.objects.filter(ativo=True).select_related('categoria'))
    novidades = [p for p in produtos_ativos if p.destaque_novidade][:20]
    if not novidades:
        novidades = produtos_ativos[:12]

    # 1. Fileira: Recém Lançados (mais novos primeiro)
    recem_lancados = sorted(
        [p for p in produtos_ativos if p.recem_lancado] or produtos_ativos,
        key=lambda p: (p.criado_em, p.id),
        reverse=True,
    )[:18]

    # 2. Fileira: Mais Populares (volume de pedidos + avaliações + destaque)
    vendas_por_produto = dict(
        ItemPedido.objects.filter(produto__isnull=False)
        .values_list('produto_id')
        .annotate(total_vendido=Sum('quantidade'))
    )
    mais_populares = sorted(
        produtos_ativos,
        key=lambda p: (
            vendas_por_produto.get(p.id, 0) * 15 + p.total_avaliacoes,
            1 if p.destaque_novidade else 0,
            float(p.nota_media),
        ),
        reverse=True,
    )[:18]

    # 3. Fileira: Mais Avaliados (maior nota média e maior número de avaliações)
    mais_avaliados = sorted(
        produtos_ativos,
        key=lambda p: (float(p.nota_media), p.total_avaliacoes, p.id),
        reverse=True,
    )[:18]

    # Mapa enxuto de produtos reais para alimentar cliques dinâmicos nas vitrines JS
    vitrines_map = {}
    for p in produtos_ativos:
        chave = p.subtema or p.tema_vitrine
        vitrines_map.setdefault(chave, []).append({
            'nome': p.nome,
            'franquia': p.franquia,
            'preco': f'R$ {p.preco:.2f}'.replace('.', ','),
            'url': p.get_absolute_url(),
            'img': p.url_imagem,
        })

    context = {
        'novidades': novidades,
        'recem_lancados': recem_lancados,
        'mais_populares': mais_populares,
        'mais_avaliados': mais_avaliados,
        'total_produtos': len(produtos_ativos),
        'vitrines_json': json.dumps(vitrines_map, ensure_ascii=False),
        'produto_destaque': novidades[0] if novidades else None,
    }
    return render(request, 'HTML/pagina_inicial.html', context)


def pagina_produto(request):
    produto = Produto.objects.filter(ativo=True).order_by('id').first()
    if produto:
        return redirect('app-ecommerce:detalhe_produto', slug=produto.slug)
    return redirect('app-ecommerce:catalogo')


def detalhe_produto(request, slug):
    produto = get_object_or_404(
        Produto.objects.select_related('categoria').prefetch_related('imagens', 'avaliacoes'),
        slug=slug,
        ativo=True,
    )

    galeria = list(produto.imagens.all())
    avaliacoes = list(produto.avaliacoes.all())

    # Cálculo de distribuição de estrelas para barra visual
    total_av = max(len(avaliacoes), 1)
    cinco_estrelas = sum(1 for a in avaliacoes if a.nota == 5)
    quatro_estrelas = sum(1 for a in avaliacoes if a.nota == 4)
    tres_ou_menos = sum(1 for a in avaliacoes if a.nota <= 3)

    pct_5 = round((cinco_estrelas / total_av) * 100) if avaliacoes else 92
    pct_4 = round((quatro_estrelas / total_av) * 100) if avaliacoes else 8
    pct_3 = round((tres_ou_menos / total_av) * 100) if avaliacoes else 0

    relacionados = (
        Produto.objects.filter(ativo=True)
        .exclude(id=produto.id)
        .select_related('categoria')
        .order_by('-destaque_novidade', 'categoria_id')[:5]
    )

    # Todos os 12 produtos para barra rápida de navegação/demonstração entre produtos
    outros_produtos = Produto.objects.filter(ativo=True).only('nome', 'slug', 'franquia', 'preco')

    context = {
        'produto': produto,
        'galeria': galeria,
        'avaliacoes': avaliacoes,
        'total_avaliacoes_exibidas': max(produto.total_avaliacoes, len(avaliacoes)),
        'pct_5': pct_5,
        'pct_4': pct_4,
        'pct_3': pct_3,
        'relacionados': relacionados,
        'outros_produtos': outros_produtos,
    }
    return render(request, 'HTML/pagina_produto.html', context)


@require_POST
def avaliar_produto(request, slug):
    produto = get_object_or_404(Produto, slug=slug, ativo=True)
    autor = (request.POST.get('autor') or '').strip()[:80]
    comentario = (request.POST.get('comentario') or '').strip()[:800]
    try:
        nota = max(1, min(5, int(request.POST.get('nota', 5))))
    except (TypeError, ValueError):
        nota = 5

    if not autor or not comentario:
        messages.error(request, 'Preencha seu nome e comentário para enviar a avaliação.')
        return redirect(f'{produto.get_absolute_url()}#aba-avaliacoes')

    AvaliacaoProduto.objects.create(
        produto=produto,
        autor=autor,
        nota=nota,
        comentario=comentario,
        data_exibicao='Agora mesmo',
        verificada=True,
    )
    media = produto.avaliacoes.aggregate(m=Avg('nota'))['m'] or Decimal('5.0')
    produto.nota_media = Decimal(str(round(float(media), 1)))
    produto.total_avaliacoes = max(produto.total_avaliacoes + 1, produto.avaliacoes.count())
    produto.save(update_fields=['nota_media', 'total_avaliacoes'])

    messages.success(request, 'Obrigado! Sua avaliação foi publicada com sucesso.')
    return redirect(f'{produto.get_absolute_url()}#aba-avaliacoes')


def catalogo(request):
    qs = Produto.objects.filter(ativo=True).select_related('categoria')
    categorias = Categoria.objects.all()

    busca = (request.GET.get('q') or '').strip()
    categoria_slug = (request.GET.get('categoria') or '').strip()
    tema = (request.GET.get('tema') or '').strip()
    ordem = (request.GET.get('ordem') or 'destaques').strip()

    categoria_ativa = None
    if categoria_slug:
        categoria_ativa = categorias.filter(slug=categoria_slug).first()
        if categoria_ativa:
            qs = qs.filter(categoria=categoria_ativa)

    if tema:
        qs = qs.filter(Q(tema_vitrine__iexact=tema) | Q(subtema__iexact=tema) | Q(tipo_peca__iexact=tema))

    if busca:
        qs = qs.filter(
            Q(nome__icontains=busca)
            | Q(franquia__icontains=busca)
            | Q(descricao_curta__icontains=busca)
            | Q(descricao__icontains=busca)
            | Q(categoria__nome__icontains=busca)
            | Q(subtema__icontains=busca)
        )

    if ordem == 'menor_preco':
        qs = qs.order_by('preco')
    elif ordem == 'maior_preco':
        qs = qs.order_by('-preco')
    elif ordem == 'nome':
        qs = qs.order_by('nome')
    elif ordem == 'recentes':
        qs = qs.order_by('-criado_em', '-id')
    elif ordem == 'populares':
        qs = qs.order_by('-total_avaliacoes', '-destaque_novidade', '-nota_media')
    elif ordem == 'avaliados':
        qs = qs.order_by('-nota_media', '-total_avaliacoes')
    else:
        qs = qs.order_by('-destaque_novidade', '-nota_media', 'id')

    context = {
        'produtos': qs,
        'categorias': categorias,
        'categoria_ativa': categoria_ativa,
        'busca': busca,
        'tema_ativo': tema,
        'ordem_ativa': ordem,
        'total_resultados': qs.count(),
    }
    return render(request, 'HTML/catalogo.html', context)


def adicionar_carrinho(request, slug):
    produto = get_object_or_404(Produto, slug=slug, ativo=True)
    dados_req = request.POST if request.method == 'POST' else request.GET

    escala_cod = dados_req.get('escala_cod', '1_6')
    if escala_cod not in ESCALAS_LABELS:
        escala_cod = '1_6'

    acabamento_cod = dados_req.get('acabamento_cod', 'pintado')
    if acabamento_cod not in ACABAMENTOS_LABELS:
        acabamento_cod = 'pintado'

    try:
        qtd = max(1, min(10, int(dados_req.get('quantidade', 1))))
    except (TypeError, ValueError):
        qtd = 1

    carrinho = request.session.get('carrinho', {})
    chave = f'{produto.slug}__{escala_cod}__{acabamento_cod}'

    if chave in carrinho:
        carrinho[chave]['quantidade'] = min(10, int(carrinho[chave]['quantidade']) + qtd)
    else:
        carrinho[chave] = {
            'slug': produto.slug,
            'escala_cod': escala_cod,
            'acabamento_cod': acabamento_cod,
            'quantidade': qtd,
        }

    request.session['carrinho'] = carrinho
    request.session.modified = True

    total_itens = sum(int(i['quantidade']) for i in carrinho.values())
    preco_unit = produto.calcular_preco_variante(escala_cod, acabamento_cod)
    comprar_agora = dados_req.get('comprar_agora') == '1'

    if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
        return JsonResponse({
            'ok': True,
            'total_itens': total_itens,
            'redirect_url': '/checkout/' if comprar_agora else '/carrinho/',
            'mensagem': f'✓ {qtd}x {produto.nome[:38]} adicionado ao carrinho!',
            'subtotal_item': float(preco_unit * qtd),
        })

    if comprar_agora:
        return redirect('app-ecommerce:checkout')

    messages.success(request, f'"{produto.nome}" foi adicionado ao seu carrinho!')
    return redirect('app-ecommerce:ver_carrinho')


@require_POST
def atualizar_carrinho(request):
    chave = request.POST.get('chave', '')
    acao = request.POST.get('acao', '')
    carrinho = request.session.get('carrinho', {})

    if acao == 'limpar':
        request.session['carrinho'] = {}
        request.session.modified = True
        messages.info(request, 'Seu carrinho foi esvaziado.')
        return redirect('app-ecommerce:ver_carrinho')

    if chave in carrinho:
        if acao == 'mais':
            carrinho[chave]['quantidade'] = min(10, int(carrinho[chave]['quantidade']) + 1)
        elif acao == 'menos':
            nova_qtd = int(carrinho[chave]['quantidade']) - 1
            if nova_qtd <= 0:
                carrinho.pop(chave, None)
            else:
                carrinho[chave]['quantidade'] = nova_qtd
        elif acao == 'remover':
            carrinho.pop(chave, None)

        request.session['carrinho'] = carrinho
        request.session.modified = True

    return redirect('app-ecommerce:ver_carrinho')


def ver_carrinho(request):
    context = _obter_carrinho_detalhado(request)
    context['sugestoes'] = Produto.objects.filter(ativo=True).order_by('-destaque_novidade')[:4]
    return render(request, 'HTML/carrinho.html', context)


def checkout(request):
    dados_carrinho = _obter_carrinho_detalhado(request)
    if not dados_carrinho['itens_carrinho']:
        messages.warning(request, 'Adicione pelo menos um produto ao carrinho antes de finalizar o pedido.')
        return redirect('app-ecommerce:catalogo')

    if request.method == 'POST':
        nome = (request.POST.get('nome_cliente') or '').strip()
        email = (request.POST.get('email') or '').strip()
        telefone = (request.POST.get('telefone') or '').strip()
        cep = (request.POST.get('cep') or '').strip()
        endereco = (request.POST.get('endereco') or '').strip()
        cidade_uf = (request.POST.get('cidade_uf') or '').strip()
        forma_pagamento = request.POST.get('forma_pagamento', 'pix')
        observacoes = (request.POST.get('observacoes') or '').strip()

        if not all([nome, email, telefone, cep, endereco, cidade_uf]):
            messages.error(request, 'Por favor, preencha todos os campos obrigatórios de entrega.')
            return render(request, 'HTML/checkout.html', dados_carrinho)

        if forma_pagamento not in dict(Pedido.PAGAMENTO_CHOICES):
            forma_pagamento = 'pix'

        subtotal = dados_carrinho['subtotal_carrinho']
        desconto = dados_carrinho['desconto_pix_carrinho'] if forma_pagamento == 'pix' else Decimal('0.00')
        frete = Decimal('0.00')  # Promoção ativa de 1ª compra frete grátis
        total = subtotal - desconto + frete

        codigo = f'AND-{uuid.uuid4().hex[:6].upper()}'
        pedido = Pedido.objects.create(
            codigo=codigo,
            nome_cliente=nome,
            email=email,
            telefone=telefone,
            cep=cep,
            endereco=endereco,
            cidade_uf=cidade_uf,
            forma_pagamento=forma_pagamento,
            observacoes=observacoes,
            subtotal=subtotal,
            desconto=desconto,
            frete=frete,
            total=total,
        )

        for item in dados_carrinho['itens_carrinho']:
            ItemPedido.objects.create(
                pedido=pedido,
                produto=item['produto'],
                nome_produto=item['produto'].nome,
                escala=item['escala_label'],
                acabamento=item['acabamento_label'],
                quantidade=item['quantidade'],
                preco_unitario=item['preco_unitario'],
            )

        # Guarda histórico de pedidos na sessão para consulta imediata em "Meus Pedidos"
        meus_codigos = request.session.get('meus_pedidos', [])
        meus_codigos.insert(0, pedido.codigo)
        request.session['meus_pedidos'] = meus_codigos[:10]
        request.session['carrinho'] = {}
        request.session.modified = True

        messages.success(request, f'Pedido #{pedido.codigo} realizado com sucesso!')
        return redirect('app-ecommerce:confirmacao_pedido', codigo=pedido.codigo)

    return render(request, 'HTML/checkout.html', dados_carrinho)


def confirmacao_pedido(request, codigo):
    pedido = get_object_or_404(Pedido.objects.prefetch_related('itens__produto'), codigo__iexact=codigo)
    return render(request, 'HTML/confirmacao_pedido.html', {'pedido': pedido})


def consultar_pedidos(request):
    termo = (request.GET.get('busca') or '').strip()
    codigos_sessao = request.session.get('meus_pedidos', [])
    pedidos = Pedido.objects.none()

    if termo:
        pedidos = Pedido.objects.filter(
            Q(codigo__iexact=termo) | Q(email__iexact=termo)
        ).prefetch_related('itens')
    elif codigos_sessao:
        pedidos = Pedido.objects.filter(codigo__in=codigos_sessao).prefetch_related('itens')

    return render(request, 'HTML/pedidos.html', {'pedidos': pedidos, 'termo': termo})


def sobre_ajuda(request):
    total_produtos = Produto.objects.filter(ativo=True).count()
    return render(request, 'HTML/sobre.html', {'total_produtos': total_produtos})


@require_POST
def assinar_newsletter(request):
    email = (request.POST.get('email') or '').strip().lower()
    proxima_url = request.POST.get('next') or request.META.get('HTTP_REFERER') or '/'
    if not email or '@' not in email:
        messages.error(request, 'Informe um e-mail válido para assinar nossa newsletter.')
        return redirect(proxima_url)

    _, criado = NewsletterInscricao.objects.get_or_create(email=email)
    if criado:
        messages.success(request, '🎉 E-mail cadastrado! Você receberá novidades e ofertas da Andrômeda Studio.')
    else:
        messages.info(request, 'Este e-mail já faz parte da lista VIP da Andrômeda Studio!')
    return redirect(proxima_url)
