from .models import Categoria, Produto


def loja_context(request):
    carrinho = request.session.get('carrinho', {})
    total_itens = sum(int(item.get('quantidade', 0)) for item in carrinho.values())
    return {
        'carrinho_total_itens': total_itens,
        'categorias_globais': Categoria.objects.all(),
        'total_produtos_loja': Produto.objects.filter(ativo=True).count(),
    }
