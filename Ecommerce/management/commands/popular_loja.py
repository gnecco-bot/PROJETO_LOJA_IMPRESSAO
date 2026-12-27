from decimal import Decimal
from django.core.management.base import BaseCommand
from Ecommerce.models import (
    AvaliacaoProduto,
    Categoria,
    ItemPedido,
    NewsletterInscricao,
    Pedido,
    Produto,
    ProdutoImagem,
)


CATEGORIAS_SEED = [
    {
        'nome': 'Action Figures 3D',
        'slug': 'figures',
        'descricao': 'Esculturas colecionáveis de games, quadrinhos, filmes e animes pintadas à mão.',
        'icone': 'fa-solid fa-person-rays',
        'ordem': 1,
    },
    {
        'nome': 'Máscaras & Cosplay',
        'slug': 'mascaras',
        'descricao': 'Capacetes e máscaras vestíveis em escala real 1:1 com acabamento realista.',
        'icone': 'fa-solid fa-mask',
        'ordem': 2,
    },
    {
        'nome': 'Maquetes & Dioramas',
        'slug': 'dioramas',
        'descricao': 'Cenários icônicos, mapas de jogos e arquiteturas em escala com detalhes ricos.',
        'icone': 'fa-solid fa-mountain-city',
        'ordem': 3,
    },
    {
        'nome': 'Suportes de Placa de Vídeo',
        'slug': 'suportes',
        'descricao': 'Suportes anti-sag em PETG térmico para placas RTX e Radeon com regulagem milimétrica.',
        'icone': 'fa-solid fa-microchip',
        'ordem': 4,
    },
    {
        'nome': 'Decorativos para Gabinete PC',
        'slug': 'decor-gabinete',
        'descricao': 'Fan grills 120mm, mini esculturas internas em PETG, covers RGB e mods para setup.',
        'icone': 'fa-solid fa-computer',
        'ordem': 5,
    },
    {
        'nome': 'Quadros & Arte 3D',
        'slug': 'quadros',
        'descricao': 'Quadros decorativos em alto-relevo 3D com iluminação LED e miniaturas clássicas.',
        'icone': 'fa-solid fa-panorama',
        'ordem': 6,
    },
    {
        'nome': 'Personalizados Sob Medida',
        'slug': 'personalizados',
        'descricao': 'Projetos exclusivos sob encomenda a partir da sua referência, ficha de RPG ou arquivo STL.',
        'icone': 'fa-solid fa-wand-magic-sparkles',
        'ordem': 7,
    },
]


PRODUTOS_SEED = [
    {
        'nome': 'Jinx League of Legends — Escultura 3D Pintura Feita à Mão',
        'slug': 'jinx-league-of-legends-escultura-3d',
        'sku': 'AND-JNX-001',
        'categoria_slug': 'figures',
        'franquia': 'League of Legends',
        'tema_vitrine': 'games',
        'subtema': 'lol',
        'tipo_peca': 'figures',
        'preco': Decimal('499.00'),
        'desconto_percentual': 15,
        'badge': 'DESTAQUE',
        'destaque_novidade': True,
        'recem_lancado': True,
        'nota_media': Decimal('4.9'),
        'total_avaliacoes': 38,
        'imagem_static': 'img/produtos/jinx-lol.jpg',
        'dimensoes': '25x23x50cm',
        'peso_estimado': '1,2kg',
        'prazo_producao': '5 a 7 dias úteis',
        'descricao_curta': 'Escultura colecionável da Jinx com lança-mísseis Fishbones e base industrial de Zaun iluminada.',
        'descricao': (
            'Leve para a sua coleção o caos estiloso de Zaun com a escultura da Jinx (League of Legends), '
            'produzida em alta definição pela Andrômeda Studio. Cada peça é impressa em 3D com calibragem fina '
            'em impressora Bambu Lab, garantindo fidelidade nos traços do rosto, nas tranças azuis e no Fishbones.\n\n'
            'Após a impressão, o modelo passa por remoção cuidadosa de suportes, lixamento progressivo, primer automotivo '
            'e pintura artesanal feita à mão com tintas acrílicas de alta pigmentação e verniz fosco protetor.'
        ),
        'destaques_lista': (
            'Base industrial de Zaun detalhada com efeito de brilho néon pintado à mão.\n'
            'Lança-mísseis Fishbones esculpido com grafites e desgaste metálico realista.\n'
            'Disponível de 30 cm (1/10) até 65 cm (1/4 Colecionador) ou versão Primer para DIY.\n'
            'Embalagem reforçada em camadas de espuma sob medida para transporte seguro.'
        ),
        'galeria': [
            ('img/produtos/jinx-lol.jpg', 'Vista frontal da escultura Jinx 3D'),
            ('img/banner-andromeda-2.jpg', 'Processo de impressão 3D e pintura artesanal no estúdio'),
            ('img/personalizados-ex2.webp', 'Detalhe de acabamento e ambientação'),
        ],
        'avaliacoes': [
            ('Lucas M.', 5, 'Qualidade absurda! A pintura à mão ficou muito fiel e quase não dá para notar marcas de camada.', 'Há 1 semana'),
            ('Mariana R.', 5, 'Peguei a versão 1/6 para o meu setup e o tamanho impressiona demais. Veio super bem embalada.', 'Há 3 semanas'),
            ('Rafael S.', 5, 'Comprei na opção Primer para pintar em casa. Veio lisinha e pronta para receber tinta!', 'Há 1 mês'),
        ],
    },
    {
        'nome': 'Kratos God of War — Estátua 3D com Machado Leviathan',
        'slug': 'kratos-god-of-war-machado-leviathan',
        'sku': 'AND-KRT-002',
        'categoria_slug': 'figures',
        'franquia': 'God of War',
        'tema_vitrine': 'games',
        'subtema': 'god',
        'tipo_peca': 'figures',
        'preco': Decimal('549.00'),
        'desconto_percentual': 18,
        'badge': 'MAIS VENDIDO',
        'destaque_novidade': True,
        'recem_lancado': True,
        'nota_media': Decimal('5.0'),
        'total_avaliacoes': 52,
        'imagem_static': 'img/produtos/kratos-gow.jpg',
        'dimensoes': '26x24x52cm',
        'peso_estimado': '1,4kg',
        'prazo_producao': '6 a 8 dias úteis',
        'descricao_curta': 'Estátua imponente do Fantasma de Esparta com Machado Leviathan rúnico e base nórdica nevada.',
        'descricao': (
            'O Deus da Guerra ganha vida nesta escultura 3D rica em texturas de couro, peles, armadura nórdica e cicatrizes. '
            'O Machado Leviathan recebe pintura especial com runas em azul glacial luminoso, contrastando com as tatuagens '
            'escarlates clássicas de Kratos.\n\n'
            'Acompanha base circular esculpida com pedras rúnicas nórdicas e efeito realista de neve estática.'
        ),
        'destaques_lista': (
            'Runas do Machado Leviathan pintadas com pigmento azul glacial de alto contraste.\n'
            'Textura realista de couro envelhecido, metal escovado e neve na base nórdica.\n'
            'Estrutura interna reforçada com preenchimento gyroid de alta densidade.\n'
            'Peça de destaque absoluto para estantes gamer e salas de coleção.'
        ),
        'galeria': [
            ('img/produtos/kratos-gow.jpg', 'Estátua Kratos God of War pintada à mão'),
            ('img/banner-andromeda-1.jpg', 'Kratos em exposição na vitrine Andrômeda Studio'),
            ('img/banner-andromeda-2.jpg', 'Busto do Kratos sendo impresso na Bambu Lab'),
        ],
        'avaliacoes': [
            ('Henrique V.', 5, 'O nível de detalhe na barba, armadura e nas runas do machado é surreal. Vale cada centavo!', 'Há 5 dias'),
            ('Camila F.', 5, 'Dei de presente para o meu marido que é fã de God of War e ele ficou sem palavras.', 'Há 2 semanas'),
        ],
    },
    {
        'nome': 'Ghost Call of Duty Warzone — Estátua Tática Colecionável',
        'slug': 'ghost-call-of-duty-warzone-estatua-3d',
        'sku': 'AND-GHS-003',
        'categoria_slug': 'figures',
        'franquia': 'Call of Duty: Warzone',
        'tema_vitrine': 'games',
        'subtema': 'cod',
        'tipo_peca': 'figures',
        'preco': Decimal('479.00'),
        'desconto_percentual': 15,
        'badge': 'NOVO',
        'destaque_novidade': True,
        'recem_lancado': True,
        'nota_media': Decimal('4.9'),
        'total_avaliacoes': 29,
        'imagem_static': 'img/produtos/ghost-cod.jpg',
        'dimensoes': '22x22x48cm',
        'peso_estimado': '1,1kg',
        'prazo_producao': '5 a 7 dias úteis',
        'descricao_curta': 'Operador Simon "Ghost" Riley com máscara caveira icônica, colete tático completo e base urbana.',
        'descricao': (
            'Inspirada no operador mais lendário da Task Force 141 em Call of Duty: Warzone, esta estátua 3D reproduz '
            'com precisão militar cada fivela do plate carrier, headset tático, rifle com supressor e a icônica balaclava '
            'de caveira.\n\n'
            'Pintura fosca em múltiplas camadas com técnica de dry-brush e weathering para simular desgaste real de combate.'
        ),
        'destaques_lista': (
            'Máscara caveira esculpida em alta definição com sombreamento anatômico.\n'
            'Equipamento tático completo com efeito weathering de poeira e concreto.\n'
            'Base diorama de escombros urbanos inclusa.\n'
            'Acabamento em verniz ultra-fosco padrão colecionável militar.'
        ),
        'galeria': [
            ('img/produtos/ghost-cod.jpg', 'Estátua Ghost Call of Duty Warzone'),
            ('img/banner-andromeda-1.jpg', 'Comparativo de escala na linha Games 3D'),
            ('img/banner-andromeda-3.jpg', 'Linha tática e cosplay Warzone'),
        ],
        'avaliacoes': [
            ('Thiago B.', 5, 'Sou fã de Warzone desde o lançamento e essa figure do Ghost ficou animal no lado do meu monitor.', 'Há 1 semana'),
            ('Pedro A.', 5, 'O acabamento fosco do colete e o sombreamento da máscara caveira são impecáveis.', 'Há 1 mês'),
        ],
    },
    {
        'nome': 'Operador Tático CS 2 — Action Figure 3D Base Bomb Site',
        'slug': 'operador-tatico-cs2-figure-3d',
        'sku': 'AND-CS2-004',
        'categoria_slug': 'figures',
        'franquia': 'Counter-Strike 2',
        'tema_vitrine': 'games',
        'subtema': 'cs',
        'tipo_peca': 'figures',
        'preco': Decimal('389.00'),
        'desconto_percentual': 12,
        'badge': 'GAMER',
        'destaque_novidade': True,
        'recem_lancado': True,
        'nota_media': Decimal('4.8'),
        'total_avaliacoes': 31,
        'imagem_static': 'img/produtos/cs2-operador.jpg',
        'dimensoes': '20x20x42cm',
        'peso_estimado': '950g',
        'prazo_producao': '5 a 7 dias úteis',
        'descricao_curta': 'Agente Contra-Terrorista de Counter-Strike 2 em posição tática sobre base inspirada em Dust II.',
        'descricao': (
            'Homenagem definitiva aos jogadores de CS:GO e Counter-Strike 2. A escultura traz o agente CT completo com '
            'capacete balístico, óculos táticos, colete pesado e rifle em posição de entrada no bomb site.\n\n'
            'A base temática reproduz o piso arenoso, caixas de madeira e sacos de areia clássicos de Dust II e Mirage.'
        ),
        'destaques_lista': (
            'Base diorama inspirada nos mapas clássicos Dust II e Mirage.\n'
            'Óculos táticos com pintura em verniz brilhante contrastando com o uniforme fosco.\n'
            'Excelente estabilidade e riqueza de detalhes nos acessórios de cinto e colete.\n'
            'Opção de personalização de nickname na plaqueta da base via WhatsApp.'
        ),
        'galeria': [
            ('img/produtos/cs2-operador.jpg', 'Operador Tático CS 2 em base Dust II'),
            ('img/banner-andromeda-2.jpg', 'Figure CS 2 finalizada na bancada do estúdio'),
        ],
        'avaliacoes': [
            ('Gabriel K.', 5, 'Pedimos para colocar a tag do nosso time na base e ficou sensacional!', 'Há 2 semanas'),
            ('Felipe N.', 5, 'Os detalhes das caixas de Dust 2 na base dão um charme absurdo para a peça.', 'Há 1 mês'),
        ],
    },
    {
        'nome': 'Drift Kitsune & Lhama Loot Fortnite — Figure 3D Colecionável',
        'slug': 'drift-fortnite-lhama-loot-figure-3d',
        'sku': 'AND-FTN-005',
        'categoria_slug': 'figures',
        'franquia': 'Fortnite',
        'tema_vitrine': 'games',
        'subtema': 'fortnite',
        'tipo_peca': 'figures',
        'preco': Decimal('369.00'),
        'desconto_percentual': 15,
        'badge': 'NOVO',
        'destaque_novidade': True,
        'recem_lancado': True,
        'nota_media': Decimal('4.9'),
        'total_avaliacoes': 22,
        'imagem_static': 'img/produtos/fortnite-drift.jpg',
        'dimensoes': '22x20x38cm',
        'peso_estimado': '880g',
        'prazo_producao': '5 a 7 dias úteis',
        'descricao_curta': 'Skin lendária Drift com máscara Kitsune acompanhada da icônica Lhama de Suprimentos na base.',
        'descricao': (
            'Uma das skins mais amadas de Fortnite eternizada em impressão 3D colorida à mão! O modelo apresenta Drift '
            'em pose dinâmica com seu sobretudo preto, magenta e dourado e máscara de raposa Kitsune, acompanhado '
            'da clássica Lhama Loot roxa e azul na mesma base.\n\n'
            'Cores vibrantes seladas com verniz protetor UV para manter o contraste vivo por anos.'
        ),
        'destaques_lista': (
            'Kit 2 em 1: acompanha personagem Drift + miniatura da Lhama Loot na base.\n'
            'Detalhes dourados metálicos pintados com tinta acrílica ouro rico.\n'
            'Base estilizada com grama estática e rochas do mapa Battle Royale.\n'
            'Presente favorito para fãs e streamers de Fortnite.'
        ),
        'galeria': [
            ('img/produtos/fortnite-drift.jpg', 'Figure Drift & Lhama Loot Fortnite'),
            ('img/banner-andromeda-3.jpg', 'Drift em composição na mesa do estúdio'),
        ],
        'avaliacoes': [
            ('enzo_gamer', 5, 'A Lhama junto na base ficou perfeita demais! As cores são muito vivas.', 'Há 10 dias'),
            ('Patrícia L.', 5, 'Comprei para o aniversário do meu filho e foi o presente que ele mais amou.', 'Há 3 semanas'),
        ],
    },
    {
        'nome': 'Hollow Knight — Diorama 3D Caverna de Cristais de Hallownest',
        'slug': 'hollow-knight-diorama-cristais-hallownest',
        'sku': 'AND-HLW-006',
        'categoria_slug': 'dioramas',
        'franquia': 'Hollow Knight',
        'tema_vitrine': 'games',
        'subtema': 'hollow',
        'tipo_peca': 'maquetes',
        'preco': Decimal('329.00'),
        'desconto_percentual': 14,
        'badge': 'POPULAR',
        'destaque_novidade': True,
        'recem_lancado': True,
        'nota_media': Decimal('5.0'),
        'total_avaliacoes': 44,
        'imagem_static': 'img/produtos/hollow-knight.jpg',
        'material': 'PLA Premium + Cristais em Resina Translúcida',
        'dimensoes': '20x20x26cm',
        'peso_estimado': '720g',
        'prazo_producao': '5 a 7 dias úteis',
        'descricao_curta': 'Diorama atmosférico do Cavaleiro empunhando o Ferrão entre ruínas musgosas e cristais translúcidos.',
        'descricao': (
            'Capture a atmosfera melancólica e mágica do Pico de Cristal de Hallownest. Este diorama combina impressão FDM '
            'de alta precisão nas escadarias de pedra e no manto esvoaçante do Cavaleiro com cristais translúcidos '
            'em tons de ciano e violeta.\n\n'
            'Na opção "Premium + Base LED", os cristais são retroiluminados internamente, funcionando também como uma '
            'luminária ambiente incrível para o seu quarto ou setup.'
        ),
        'destaques_lista': (
            'Cristais translúcidos em azul e violeta que difundem luz de forma mágica.\n'
            'Aplicação artesanal de musgo cenográfico nas ruínas de pedra.\n'
            'Máscara branca com acabamento acetinado liso sem linhas aparentes.\n'
            'Compatível com upgrade de iluminação LED embutida na base.'
        ),
        'galeria': [
            ('img/produtos/hollow-knight.jpg', 'Diorama Hollow Knight Pico de Cristal'),
            ('img/personalizados-ex2.webp', 'Exemplo de iluminação em dioramas temáticos'),
        ],
        'avaliacoes': [
            ('Beatriz C.', 5, 'Peguei com a opção de Base LED e os cristais acendem de verdade! Coisa mais linda do meu quarto.', 'Há 4 dias'),
            ('Gustavo H.', 5, 'Fidelidade absurda à arte do jogo. O musgo nas pedras dá muita vida ao diorama.', 'Há 2 semanas'),
        ],
    },
    {
        'nome': 'Batman DC Comics — Estátua 3D em Gárgula Gótica de Gotham',
        'slug': 'batman-dc-estatua-3d-gargula-gotham',
        'sku': 'AND-BAT-007',
        'categoria_slug': 'figures',
        'franquia': 'DC Comics',
        'tema_vitrine': 'comics',
        'subtema': 'dc',
        'tipo_peca': 'figures',
        'preco': Decimal('529.00'),
        'desconto_percentual': 16,
        'badge': 'COLEÇÃO',
        'destaque_novidade': True,
        'recem_lancado': True,
        'nota_media': Decimal('4.9'),
        'total_avaliacoes': 35,
        'imagem_static': 'img/produtos/batman-gargula.jpg',
        'dimensoes': '28x24x54cm',
        'peso_estimado': '1,5kg',
        'prazo_producao': '6 a 8 dias úteis',
        'descricao_curta': 'O Cavaleiro das Trevas agachado sobre uma gárgula arquitetônica de Gotham com capa dramática.',
        'descricao': (
            'Inspirada nas clássicas capas dos quadrinhos da DC e na série Arkham, esta estátua mostra o Batman '
            'vigiando Gotham do topo de uma gárgula gótica esculpida em textura de pedra antiga.\n\n'
            'O traje combina placas táticas em cinza grafite, cinto de utilidades em bronze envelhecido e capa com '
            'sombreamento profundo.'
        ),
        'destaques_lista': (
            'Base de gárgula gótica com pintura realista de cantaria de pedra envelhecida.\n'
            'Contraste sutil entre armadura grafite acetinada, cinto metálico e capa fosca.\n'
            'Silhueta dramática que valoriza iluminação lateral em estantes.\n'
            'Divisão inteligente de encaixes invisíveis para máxima resistência.'
        ),
        'galeria': [
            ('img/produtos/batman-gargula.jpg', 'Estátua Batman em Gárgula Gótica'),
            ('img/personalizados-ex3.webp', 'Acabamento de escultura de colecionador'),
        ],
        'avaliacoes': [
            ('Rodrigo P.', 5, 'A textura de pedra da gárgula parece cimento real de tão bem pintada. Peça digna de estúdio grande!', 'Há 1 semana'),
            ('André T.', 5, 'Imponente demais na escala 1/6. Já quero o Coringa para fazer par.', 'Há 1 mês'),
        ],
    },
    {
        'nome': 'Máscara Cosplay Mercenário Marvel — Escala Real 1:1 Vestível',
        'slug': 'mascara-cosplay-mercenario-marvel-1-1',
        'sku': 'AND-MSK-008',
        'categoria_slug': 'mascaras',
        'franquia': 'Marvel Comics',
        'tema_vitrine': 'comics',
        'subtema': 'marvel',
        'tipo_peca': 'mascaras',
        'preco': Decimal('349.00'),
        'desconto_percentual': 15,
        'badge': 'COSPLAY 1:1',
        'destaque_novidade': False,
        'recem_lancado': True,
        'nota_media': Decimal('4.9'),
        'total_avaliacoes': 27,
        'imagem_static': 'img/produtos/mascara-mercenaria.jpg',
        'material': 'PLA+ de Alto Impacto + Ímãs de Neodímio',
        'dimensoes': '21x24x28cm (Escala 1:1)',
        'peso_estimado': '620g',
        'prazo_producao': '5 a 7 dias úteis',
        'descricao_curta': 'Capacete/máscara em tamanho real com fechamento por ímãs de neodímio, lentes teladas e pedestal.',
        'descricao': (
            'Perfeita tanto para usar em eventos de cosplay quanto para expor na estante! Impressa em múltiplas partes '
            'que se unem por ímãs de neodímio de alta força, facilitando vestir e tirar em segundos.\n\n'
            'Conta com textura micro-trançada fiel aos filmes, lentes brancas respiráveis com excelente visibilidade '
            'interna e acolchoamento interno em EVA macio.'
        ),
        'destaques_lista': (
            'Sistema de encaixe rápido com ímãs de neodímio embutidos.\n'
            'Lentes brancas em malha perfurada que permitem enxergar claramente por dentro.\n'
            'Revestimento interno com espuma EVA confortável e respirável.\n'
            'Acompanha suporte expositor preto fosco para deixar na mesa ou estante.'
        ),
        'galeria': [
            ('img/produtos/mascara-mercenaria.jpg', 'Máscara Cosplay 1:1 no pedestal expositor'),
            ('img/banner-andromeda-3.jpg', 'Linha de máscaras cosplay 3D Andrômeda Studio'),
        ],
        'avaliacoes': [
            ('Matheus D.', 5, 'Usei na CCXP o dia inteiro! Os ímãs seguram muito firme e dá para enxergar super bem.', 'Há 2 semanas'),
            ('Juliana S.', 5, 'Quando não estou usando fica no suporte em cima do PC, parece prop oficial de cinema.', 'Há 1 mês'),
        ],
    },
    {
        'nome': 'Kit Customização de Gabinete — Suporte GPU + 2x Fan Grills 3D',
        'slug': 'kit-gabinete-suporte-gpu-fan-grills-3d',
        'sku': 'AND-GAB-009',
        'categoria_slug': 'suportes',
        'franquia': 'Setup Gamer Custom',
        'tema_vitrine': 'gabinetes',
        'subtema': 'jogo',
        'tipo_peca': 'suportes',
        'preco': Decimal('149.90'),
        'desconto_percentual': 20,
        'badge': 'SETUP',
        'destaque_novidade': False,
        'recem_lancado': True,
        'nota_media': Decimal('4.8'),
        'total_avaliacoes': 41,
        'imagem_static': 'img/produtos/kit-gabinete-gpu.jpg',
        'material': 'PETG Resistente ao Calor (até 80°C)',
        'dimensoes': 'Suporte ajustável 7–14cm + Grills 120mm',
        'peso_estimado': '280g',
        'prazo_producao': '3 a 5 dias úteis',
        'descricao_curta': 'Elimine o empenamento da placa de vídeo e personalize os fans de 120mm do seu gabinete gamer.',
        'descricao': (
            'Desenvolvido especificamente para o interior de gabinetes gamer, este kit é impresso em filamento PETG '
            'de alta resistência térmica (não deforma com o calor interno da GPU ou CPU).\n\n'
            'Inclui 1 suporte telescópico com rosca oculta milimétrica para placas RTX/Radeon pesadas (com borracha '
            'antivibração nas extremidades) e 2 Fan Grills de 120mm com design cyberpunk hexagonal/dragão.'
        ),
        'destaques_lista': (
            'Impresso em PETG térmico: suporta altas temperaturas dentro do gabinete.\n'
            'Altura regulável por rosca suave de 70 mm a 140 mm com base magnética.\n'
            'Acompanha 2 grades decorativas padrão 120mm de baixa restrição de fluxo de ar.\n'
            'Pintura preto fosco com detalhes em roxo metálico Andrômeda.'
        ),
        'galeria': [
            ('img/produtos/kit-gabinete-gpu.jpg', 'Kit Suporte GPU + Fan Grills 120mm'),
        ],
        'avaliacoes': [
            ('Igor M.', 5, 'Segura minha RTX 4070 Ti tranquilamente sem vibrar e combinou demais com os LEDs roxos do PC.', 'Há 6 dias'),
            ('Daniel O.', 5, 'Ótimo saber que é feito em PETG, já uso há 2 meses com o PC quente e continua intacto.', 'Há 2 meses'),
        ],
    },
    {
        'nome': 'Rocky Balboa Clássico — Figure 3D Escala 1/10 Pintura Manual',
        'slug': 'rocky-balboa-classico-figure-3d',
        'sku': 'AND-RCK-010',
        'categoria_slug': 'figures',
        'franquia': 'Cinema Clássico',
        'tema_vitrine': 'filmes',
        'subtema': 'filme',
        'tipo_peca': 'figures',
        'preco': Decimal('249.90'),
        'desconto_percentual': 15,
        'badge': 'CLÁSSICO',
        'destaque_novidade': False,
        'recem_lancado': True,
        'nota_media': Decimal('4.9'),
        'total_avaliacoes': 19,
        'imagem_static': 'img/rockbalboa.webp',
        'dimensoes': '14x14x26cm',
        'peso_estimado': '480g',
        'prazo_producao': '4 a 6 dias úteis',
        'descricao_curta': 'O Garanhão Italiano eternizado em escultura colecionável com luvas vermelhas e calção clássico.',
        'descricao': (
            'Para os amantes da sétima arte e de histórias de superação: a figure colecionável do lendário Rocky Balboa '
            'reproduz a postura clássica de ringue, musculatura esculpida e pintura manual detalhada nas luvas de boxe '
            'e no calção estrelado.\n\n'
            'Tamanho ideal para mesas de escritório, estantes de filmes e presentes memoráveis.'
        ),
        'destaques_lista': (
            'Escultura clássica inspirada nos filmes icônicos de boxe.\n'
            'Luvas com verniz acetinado que imita o brilho real do couro esportivo.\n'
            'Base circular de ringue inclusa para estabilidade total.\n'
            'Ótimo custo-benefício para iniciar sua coleção de cinema.'
        ),
        'galeria': [
            ('img/rockbalboa.webp', 'Figure Rocky Balboa Escala 1/10'),
        ],
        'avaliacoes': [
            ('Carlos E.', 5, 'Meu pai é fã do Rocky desde os anos 80, dei de presente e hoje fica na mesa do escritório dele!', 'Há 2 semanas'),
        ],
    },
    {
        'nome': 'Miniatura Fusca Clássico 3D — Edição Colecionador Detalhada',
        'slug': 'miniatura-fusca-classico-3d-colecionador',
        'sku': 'AND-FSC-011',
        'categoria_slug': 'quadros',
        'franquia': 'Automobilismo Clássico',
        'tema_vitrine': 'filmes',
        'subtema': 'filme',
        'tipo_peca': 'quadros',
        'preco': Decimal('189.90'),
        'desconto_percentual': 10,
        'badge': 'RETRÔ',
        'destaque_novidade': False,
        'recem_lancado': True,
        'nota_media': Decimal('4.8'),
        'total_avaliacoes': 16,
        'imagem_static': 'img/fusca-teste/imagem1.jpg',
        'tinta_usada': 'Tinta automotiva acrílica + verniz brilhante + detalhes cromados',
        'dimensoes': '22x10x9cm (Escala 1/18)',
        'peso_estimado': '390g',
        'prazo_producao': '5 a 7 dias úteis',
        'descricao_curta': 'Réplica em escala 1/18 do eterno Fusca com pintura automotiva brilhante e para-choques cromados.',
        'descricao': (
            'Uma joia retrô produzida em impressão 3D com acabamento automotivo liso e polido. Cada curva dos para-lamas, '
            'calotas, faróis e frisos recebe atenção artesanal para entregar uma miniatura cheia de nostalgia.\n\n'
            'Você ainda pode solicitar a cor exata e a placa personalizada do carro da sua família nas observações do pedido!'
        ),
        'destaques_lista': (
            'Galeria completa com 5 ângulos reais da peça produzida.\n'
            'Acabamento polido com verniz brilhante e detalhes em cromo líquido.\n'
            'Possibilidade de personalizar a cor da carroceria e as letras/números da placa.\n'
            'Rodas livres e interior detalhado com volante clássico.'
        ),
        'galeria': [
            ('img/fusca-teste/imagem1.jpg', 'Fusca Clássico 3D — Vista frontal 3/4'),
            ('img/fusca-teste/imagem2.jpg', 'Fusca Clássico 3D — Perfil lateral'),
            ('img/fusca-teste/imagem3.jpg', 'Fusca Clássico 3D — Vista traseira'),
            ('img/fusca-teste/imagem4.jpg', 'Fusca Clássico 3D — Detalhes de acabamento'),
            ('img/fusca-teste/Imagem5.jpg', 'Fusca Clássico 3D — Ângulo superior'),
        ],
        'avaliacoes': [
            ('Roberto G.', 5, 'Pedi na mesma cor azul do Fusca 74 que meu avô tinha e até a placa fizeram igual. Emocionante!', 'Há 3 semanas'),
            ('Fernanda M.', 5, 'O brilho da pintura nem parece impressão 3D, acabamento liso impecável.', 'Há 1 mês'),
        ],
    },
    {
        'nome': 'Projeto Personalizado — Maquete ou Diorama 3D Sob Encomenda',
        'slug': 'maquete-diorama-personalizado-sob-encomenda',
        'sku': 'AND-PRS-012',
        'categoria_slug': 'personalizados',
        'franquia': 'Sob Encomenda Andrômeda',
        'tema_vitrine': 'personalizados',
        'subtema': 'personalizado',
        'tipo_peca': 'personalizados',
        'preco': Decimal('419.90'),
        'desconto_percentual': 12,
        'badge': 'EXCLUSIVO',
        'destaque_novidade': False,
        'recem_lancado': True,
        'nota_media': Decimal('5.0'),
        'total_avaliacoes': 33,
        'imagem_static': 'img/personalizados-ex1.webp',
        'dimensoes': 'Sob medida (padrão 30x25x25cm)',
        'peso_estimado': '1,0kg a 2,5kg',
        'prazo_producao': '7 a 12 dias úteis',
        'descricao_curta': 'Transformamos seu arquivo STL, personagem de RPG, maquete arquitetônica ou cena favorita em realidade.',
        'descricao': (
            'Tem um personagem próprio de RPG, uma cena específica de anime/game ou precisa de uma maquete arquitetônica '
            'de apresentação? A equipe da Andrômeda Studio cuida desde a preparação e fatiamento do modelo 3D até '
            'a pintura e ambientação completa.\n\n'
            'Você pode fechar a encomenda base pelo site e detalhar sua referência nas observações do checkout ou pelo '
            'nosso WhatsApp com acompanhamento fotográfico de cada etapa!'
        ),
        'destaques_lista': (
            'Aceitamos arquivos STL/OBJ próprios ou buscamos/adaptamos o modelo com você.\n'
            'Acompanhamento com fotos da impressão, primer e pintura antes do envio.\n'
            'Opções com vegetação cenográfica, resina simulando água e iluminação LED.\n'
            'Atendimento consultivo direto com nossos artistas 3D.'
        ),
        'galeria': [
            ('img/personalizados-ex1.webp', 'Maquete personalizada produzida sob encomenda'),
            ('img/personalizados-ex2.webp', 'Diorama temático rico em detalhes'),
            ('img/personalizados-ex3.webp', 'Escultura exclusiva pintada à mão'),
        ],
        'avaliacoes': [
            ('Bruno L.', 5, 'Mandei o STL do meu personagem de D&D em tamanho maior e pintaram exatamente nas cores da ficha!', 'Há 1 semana'),
            ('Arq. Vanessa P.', 5, 'Fizemos duas maquetes volumétricas para apresentação de cliente e a precisão foi nota 10.', 'Há 1 mês'),
        ],
    },
    # ==================== 20 NOVOS PRODUTOS (#13 a #32) ====================
    # --- QUADROS 3D (3) ---
    {
        'nome': 'Quadro 3D Alto-Relevo Mapa Topográfico Reino Subterrâneo',
        'slug': 'quadro-3d-alto-relevo-mapa-reino-subterraneo',
        'sku': 'AND-QDR-013',
        'categoria_slug': 'quadros',
        'franquia': 'Games Indie & Fantasia',
        'tema_vitrine': 'games',
        'subtema': 'hollow',
        'tipo_peca': 'quadros',
        'preco': Decimal('199.90'),
        'desconto_percentual': 15,
        'badge': 'QUADRO 3D',
        'destaque_novidade': False,
        'recem_lancado': True,
        'nota_media': Decimal('4.9'),
        'total_avaliacoes': 26,
        'imagem_static': 'img/produtos/quadro-mapa-3d.jpg',
        'dimensoes': '32x32x4cm',
        'peso_estimado': '640g',
        'prazo_producao': '4 a 6 dias úteis',
        'descricao_curta': 'Quadro decorativo em múltiplas camadas 3D com relevo topográfico prateado e detalhes violeta.',
        'descricao': (
            'Transforme a parede do seu setup com arte tridimensional palpável. Este quadro em moldura preta fosca '
            'combina 5 níveis de profundidade impressos em 3D que formam galerias, brasões e cavernas de um mapa '
            'de fantasia sombria.\n\n'
            'A pintura combina preto obsidiana, prata envelhecida em dry-brush e acentos sutis em violeta metálico.'
        ),
        'destaques_lista': (
            'Relevo 3D real com 5 camadas sobrepostas dentro de moldura estilo caixa.\n'
            'Acompanha suporte traseiro embutido pronto para pendurar sem furar com fita 3M ou parafuso.\n'
            'Acabamento em prata antiga escovada à mão sobre fundo obsidiana.\n'
            'Peça leve, resistente e exclusiva para paredes de quartos gamer e escritórios.'
        ),
        'galeria': [
            ('img/produtos/quadro-mapa-3d.jpg', 'Quadro 3D Mapa em Alto-Relevo'),
            ('img/produtos/hollow-knight.jpg', 'Combinação com a linha Hallownest'),
        ],
        'avaliacoes': [
            ('Caio R.', 5, 'Pendurei acima do monitor ultrawide e o efeito de sombra que o relevo faz com a luz do quarto é incrível!', 'Há 3 dias'),
        ],
    },
    {
        'nome': 'Quadro 3D Oni Samurai & Katanas Cyberpunk com LED Roxo',
        'slug': 'quadro-3d-oni-samurai-katanas-cyberpunk-led',
        'sku': 'AND-QDR-014',
        'categoria_slug': 'quadros',
        'franquia': 'Cyberpunk Samurai',
        'tema_vitrine': 'gabinetes',
        'subtema': 'anime',
        'tipo_peca': 'quadros',
        'preco': Decimal('269.90'),
        'desconto_percentual': 18,
        'badge': 'LED INCLUSO',
        'destaque_novidade': True,
        'recem_lancado': True,
        'nota_media': Decimal('5.0'),
        'total_avaliacoes': 47,
        'imagem_static': 'img/produtos/quadro-katana-led.jpg',
        'material': 'PLA+ Metálico + Fita LED USB 5V Embutida',
        'dimensoes': '30x40x5,5cm',
        'peso_estimado': '850g',
        'prazo_producao': '5 a 7 dias úteis',
        'descricao_curta': 'Quadro shadow-box com brasão Oni Samurai e katanas cruzadas saltando da moldura com halo de LED.',
        'descricao': (
            'O encontro da estética samurai tradicional com o futurismo cyberpunk! A escultura central da máscara Oni '
            'e das duas katanas cruzadas se projeta para fora do plano do quadro em alto-relevo dramático.\n\n'
            'Conta com iluminação LED roxa interna oculta na borda da moldura (alimentação USB 5V ou powerbank), '
            'criando uma aura luminosa perfeita para gravações, lives e setups noturnos.'
        ),
        'destaques_lista': (
            'Iluminação LED roxa interna inclusa com cabo USB discreto.\n'
            'Katanas e chifres Oni esculpidos em 3D saltando além do plano da moldura.\n'
            'Pintura automotiva em gunmetal, carmesim e ouro envelhecido.\n'
            'Pode ser usado tanto pendurado na parede quanto apoiado na bancada.'
        ),
        'galeria': [
            ('img/produtos/quadro-katana-led.jpg', 'Quadro 3D Oni Samurai com LED aceso'),
            ('img/produtos/mascara-oni-cyberpunk.jpg', 'Par perfeito com a Máscara Oni 1:1'),
        ],
        'avaliacoes': [
            ('StreamerKira', 5, 'Fica no fundo da minha webcam nas lives e todo dia alguém no chat pergunta onde comprei!', 'Há 4 dias'),
            ('Leonardo S.', 5, 'O acabamento metálico das espadas e o LED embutido dão um aspecto super premium.', 'Há 2 semanas'),
        ],
    },
    {
        'nome': 'Quadro 3D Brasão Heráldico & Espadas Medievais em Relevo',
        'slug': 'quadro-3d-brasao-heraldico-espadas-relevo',
        'sku': 'AND-QDR-015',
        'categoria_slug': 'quadros',
        'franquia': 'Fantasia Medieval',
        'tema_vitrine': 'games',
        'subtema': 'god',
        'tipo_peca': 'quadros',
        'preco': Decimal('219.90'),
        'desconto_percentual': 14,
        'badge': 'DECOR 3D',
        'destaque_novidade': False,
        'recem_lancado': True,
        'nota_media': Decimal('4.8'),
        'total_avaliacoes': 19,
        'imagem_static': 'img/produtos/quadro-mapa-3d.jpg',
        'dimensoes': '28x36x4,5cm',
        'peso_estimado': '710g',
        'prazo_producao': '4 a 6 dias úteis',
        'descricao_curta': 'Arte de parede em relevo profundo inspirada em guildas medievais, RPGs e fortalezas clássicas.',
        'descricao': (
            'Peça decorativa de parede com acabamento que simula metal forjado e pedra esculpida, pesando menos de 800g '
            'graças à engenharia de preenchimento interno em colmeia 3D.\n\n'
            'Ideal para salas de jogos de tabuleiro, estúdios de RPG e colecionadores de fantasia épica.'
        ),
        'destaques_lista': (
            'Efeito realista de ferro forjado e bronze escovado sem peso excessivo.\n'
            'Moldura rígida integrada impressa sem emendas aparentes.\n'
            'Fácil instalação com ganchos niveladores traseiros.\n'
            'Aceita personalização de brasão de guilda sob consulta.'
        ),
        'galeria': [
            ('img/produtos/quadro-mapa-3d.jpg', 'Detalhe do relevo metálico na moldura'),
            ('img/produtos/maquete-castelo-3d.jpg', 'Coleção Fantasia Medieval Andrômeda'),
        ],
        'avaliacoes': [
            ('Vitor M.', 5, 'Colocamos três quadros da loja na sala onde jogamos RPG e mudou completamente o clima!', 'Há 2 semanas'),
        ],
    },

    # --- PERSONALIZADOS (3) ---
    {
        'nome': 'Miniatura Personalizada RPG / D&D — Seu Herói Impresso em 3D',
        'slug': 'miniatura-personalizada-rpg-dnd-heroi-3d',
        'sku': 'AND-PRS-016',
        'categoria_slug': 'personalizados',
        'franquia': 'RPG de Mesa & D&D',
        'tema_vitrine': 'personalizados',
        'subtema': 'personalizado',
        'tipo_peca': 'personalizados',
        'preco': Decimal('169.90'),
        'desconto_percentual': 15,
        'badge': 'SOB MEDIDA',
        'destaque_novidade': False,
        'recem_lancado': True,
        'nota_media': Decimal('5.0'),
        'total_avaliacoes': 58,
        'imagem_static': 'img/produtos/miniatura-rpg-custom.jpg',
        'tipo_impressao': 'Alta Definição 0.08mm Layer Height',
        'dimensoes': 'Escala Mesa (7,5cm) até Estátua (25cm)',
        'peso_estimado': '180g',
        'prazo_producao': '5 a 8 dias úteis',
        'descricao_curta': 'Envie seu arquivo HeroForge/Eldritch Foundry ou descrição da ficha e receba seu personagem pintado à mão!',
        'descricao': (
            'Dê vida física ao personagem da sua campanha de Dungeons & Dragons, Tormenta20, Ordem Paranormal ou Pathfinder! '
            'Imprimimos seu arquivo STL personalizado (como HeroForge, TitanCraft ou modelo próprio) com camadas '
            'ultrafinas de 0.08mm para preservar cada detalhe de armadura, rosto e magia.\n\n'
            'Nossos artistas pintam fielmente a paleta de cores descrita por você nas observações do pedido.'
        ),
        'destaques_lista': (
            'Compatível com qualquer arquivo STL exportado do HeroForge ou similar.\n'
            'Pintura manual fiel às cores da sua ficha de personagem.\n'
            'Base texturizada temática (masmorra, floresta, gelo ou lava) inclusa.\n'
            'Brinde: acompanha 1 dado D20 temático na primeira encomenda!'
        ),
        'galeria': [
            ('img/produtos/miniatura-rpg-custom.jpg', 'Miniatura Paladino Arcano pintada à mão'),
            ('img/personalizados-ex3.webp', 'Acabamento detalhado de personagem customizado'),
        ],
        'avaliacoes': [
            ('Mestre Danilo', 5, 'Encomendei o grupo inteiro de 5 jogadores para o final da campanha. Todo mundo chorou quando viu!', 'Há 5 dias'),
            ('Larissa K.', 5, 'A lâmina mágica roxa da minha personagem ficou idêntica à arte que mandei.', 'Há 2 semanas'),
        ],
    },
    {
        'nome': 'Troféu Gamer & Esports 3D Personalizado para Torneios e Lives',
        'slug': 'trofeu-gamer-esports-3d-personalizado',
        'sku': 'AND-PRS-017',
        'categoria_slug': 'personalizados',
        'franquia': 'Esports & Campeonatos',
        'tema_vitrine': 'personalizados',
        'subtema': 'personalizado',
        'tipo_peca': 'personalizados',
        'preco': Decimal('229.90'),
        'desconto_percentual': 15,
        'badge': 'PERSONALIZÁVEL',
        'destaque_novidade': False,
        'recem_lancado': True,
        'nota_media': Decimal('4.9'),
        'total_avaliacoes': 24,
        'imagem_static': 'img/produtos/trofeu-esports-3d.jpg',
        'tinta_usada': 'Ouro Champanhe Metálico + Preto Carbono + Verniz Automotivo',
        'dimensoes': '18x18x34cm',
        'peso_estimado': '790g (base com contrapeso)',
        'prazo_producao': '5 a 8 dias úteis',
        'descricao_curta': 'Troféu imponente com peso real na base e gravação 3D personalizada para campeonatos, clãs e metas de canal.',
        'descricao': (
            'Organizando um campeonato de CS 2, Valorant, LoL, FIFA ou quer celebrar uma marca histórica do seu canal? '
            'Criamos troféus 3D exclusivos com acabamento metálico ouro champanhe, preto carbono e cristais translúcidos.\n\n'
            'A base octogonal recebe contrapeso interno para proporcionar sensação sólida e nobre nas mãos do campeão, '
            'além de plaqueta frontal em relevo com o nome do evento ou vencedor.'
        ),
        'destaques_lista': (
            'Base com lastro interno: peso firme e estável de troféu profissional.\n'
            'Plaqueta frontal personalizada com nome do torneio, temporada e campeão.\n'
            'Pintura bicomponente ouro champanhe e carbono acetinado.\n'
            'Desconto progressivo para kits de 1º, 2º e 3º lugar via WhatsApp.'
        ),
        'galeria': [
            ('img/produtos/trofeu-esports-3d.jpg', 'Troféu Esports 3D Ouro & Violeta'),
        ],
        'avaliacoes': [
            ('Liga Universitária SP', 5, 'Fizemos os troféus do nosso torneio de Valorant e deram de 10 a 0 nos troféus genéricos de acrílico!', 'Há 1 semana'),
        ],
    },
    {
        'nome': 'Busto ou Mascote 3D Personalizado Sob Encomenda Exclusiva',
        'slug': 'busto-mascote-3d-personalizado-sob-encomenda',
        'sku': 'AND-PRS-018',
        'categoria_slug': 'personalizados',
        'franquia': 'Andrômeda Custom Studio',
        'tema_vitrine': 'personalizados',
        'subtema': 'personalizado',
        'tipo_peca': 'personalizados',
        'preco': Decimal('289.90'),
        'desconto_percentual': 12,
        'badge': 'ARTE ÚNICA',
        'destaque_novidade': False,
        'recem_lancado': True,
        'nota_media': Decimal('4.9'),
        'total_avaliacoes': 21,
        'imagem_static': 'img/personalizados-ex3.webp',
        'dimensoes': '16x16x24cm',
        'peso_estimado': '620g',
        'prazo_producao': '7 a 10 dias úteis',
        'descricao_curta': 'Transformamos o mascote da sua marca, pet ou personagem autoral em um busto colecionável pintado à mão.',
        'descricao': (
            'Ideal para criadores de conteúdo, empresas, artistas digitais e presentes inesquecíveis. A partir de fotos '
            'ou modelo 3D, produzimos um busto ou mascote de mesa com pedestal clássico e acabamento artístico completo.'
        ),
        'destaques_lista': (
            'Aprovação prévia do preview 3D antes de iniciar a impressão.\n'
            'Pintura artística multicamadas com proteção contra desbotamento.\n'
            'Pedestal elegante com opção de nome ou logotipo em alto-relevo.\n'
            'Embalagem especial pronta para presentear.'
        ),
        'galeria': [
            ('img/personalizados-ex3.webp', 'Escultura personalizada pintada à mão'),
            ('img/personalizados-ex1.webp', 'Projetos sob encomenda Andrômeda Studio'),
        ],
        'avaliacoes': [
            ('Estúdio Nebula', 5, 'Mandamos fazer o mascote da nossa agência para deixar na recepção e todo cliente elogia!', 'Há 3 semanas'),
        ],
    },

    # --- ITENS DECORATIVOS PARA GABINETE DE COMPUTADORES (3) ---
    {
        'nome': 'Kit 4x Fan Grills Decorativas 120mm para Gabinete (Oni, Dragão, Mecha & Galáxia)',
        'slug': 'kit-4-fan-grills-decorativas-120mm-gabinete',
        'sku': 'AND-DEC-019',
        'categoria_slug': 'decor-gabinete',
        'franquia': 'PC Modding & Setup',
        'tema_vitrine': 'gabinetes',
        'subtema': 'jogo',
        'tipo_peca': 'suportes',
        'preco': Decimal('99.90'),
        'desconto_percentual': 20,
        'badge': 'KIT 4 PEÇAS',
        'destaque_novidade': False,
        'recem_lancado': True,
        'nota_media': Decimal('4.9'),
        'total_avaliacoes': 49,
        'imagem_static': 'img/produtos/decor-gabinete-grills.jpg',
        'material': 'PETG Térmico Antiempenamento',
        'dimensoes': '120x120x4mm cada ( Furação universal PC )',
        'peso_estimado': '160g (kit com 4)',
        'prazo_producao': '2 a 4 dias úteis',
        'descricao_curta': 'Personalize as ventoinhas ARGB do seu PC com 4 grades temáticas de alto fluxo de ar em PETG.',
        'descricao': (
            'Dê personalidade imediata para a lateral de vidro do seu gabinete! O kit traz 4 Fan Grills no padrão universal '
            'de 120mm com geometria vazada otimizada para não prejudicar o airflow nem gerar ruído de turbulência.\n\n'
            'Quando instaladas na frente de fans ARGB, os recortes projetam silhuetas incríveis de Oni, Dragão, Mecha '
            'Hexagonal e Espiral Andrômeda.'
        ),
        'destaques_lista': (
            'Furação padrão 105x105mm compatível com qualquer fan 120mm do mercado.\n'
            'Impressas em PETG resistente ao calor interno do computador.\n'
            'Geometria chanfrada que preserva o fluxo de ar (airflow friendly).\n'
            'Acompanha 16 parafusos pretos para instalação rápida.'
        ),
        'galeria': [
            ('img/produtos/decor-gabinete-grills.jpg', 'Kit 4 Fan Grills 120mm + Mini Figure Interna'),
            ('img/produtos/kit-gabinete-gpu.jpg', 'Combinação com Suporte de GPU no gabinete'),
        ],
        'avaliacoes': [
            ('Renan Setup', 5, 'Ficou absurdo nos meus fans Lian Li! Não subiu 1 grau sequer na temperatura e o visual mudou 100%.', 'Há 4 dias'),
            ('Murilo G.', 5, 'Encaixe milimétrico nos parafusos de 120mm e pintura roxa metálica linda.', 'Há 2 semanas'),
        ],
    },
    {
        'nome': 'Mini Figure Decorativa Interna para Gabinete PC & Backplate de GPU (PETG)',
        'slug': 'mini-figure-decorativa-interna-gabinete-pc',
        'sku': 'AND-DEC-020',
        'categoria_slug': 'decor-gabinete',
        'franquia': 'PC Modding & Setup',
        'tema_vitrine': 'gabinetes',
        'subtema': 'anime',
        'tipo_peca': 'suportes',
        'preco': Decimal('119.90'),
        'desconto_percentual': 15,
        'badge': 'SAFE P/ GPU',
        'destaque_novidade': False,
        'recem_lancado': True,
        'nota_media': Decimal('4.9'),
        'total_avaliacoes': 34,
        'imagem_static': 'img/produtos/decor-gabinete-grills.jpg',
        'material': 'PETG Alta Temperatura (suporta até 85°C)',
        'dimensoes': '7x6x9cm (Base isolante antiderrapante)',
        'peso_estimado': '95g',
        'prazo_producao': '3 a 5 dias úteis',
        'descricao_curta': 'Mini escultura espacial/gamer em PETG térmico projetada para ficar com segurança sobre a GPU ou PSU cover.',
        'descricao': (
            'Ao contrário de bonecos comuns de PVC/PLA que podem amolecer com o calor do backplate da placa de vídeo, '
            'nossa linha de Mini Figures Internas de Gabinete é fabricada exclusivamente em PETG de engenharia com '
            'sapatas de silicone térmico isolante na base.\n\n'
            'Ultralight (apenas 95g) para não forçar o slot PCI-Express e dar um toque único atrás do vidro temperado!'
        ),
        'destaques_lista': (
            '100% segura para o interior do PC: não amolece com o calor do backplate.\n'
            'Base com pés de silicone macio que não riscam e não conduzem eletricidade.\n'
            'Peso pluma de 95g pensado para apoiar sobre a GPU ou shroud da fonte.\n'
            'Pintura reativa que realça sob luzes RGB/ARGB do gabinete.'
        ),
        'galeria': [
            ('img/produtos/decor-gabinete-grills.jpg', 'Mini escultura interna ao lado das grills'),
            ('img/produtos/kit-gabinete-gpu.jpg', 'Acessórios internos para gabinete gamer'),
        ],
        'avaliacoes': [
            ('Fábio RTX', 5, 'Deixei em cima da minha RTX 4080 rodando Cyberpunk no talo e a peça continua firme e intacta!', 'Há 1 semana'),
        ],
    },
    {
        'nome': 'Cover Decorativo Iluminado PSU Shroud & Placa Lateral para Gabinete',
        'slug': 'cover-decorativo-psu-shroud-placa-gabinete-3d',
        'sku': 'AND-DEC-021',
        'categoria_slug': 'decor-gabinete',
        'franquia': 'Setup Gamer Custom',
        'tema_vitrine': 'gabinetes',
        'subtema': 'serie',
        'tipo_peca': 'suportes',
        'preco': Decimal('159.90'),
        'desconto_percentual': 16,
        'badge': 'MOD RGB',
        'destaque_novidade': False,
        'recem_lancado': True,
        'nota_media': Decimal('4.8'),
        'total_avaliacoes': 22,
        'imagem_static': 'img/produtos/kit-gabinete-gpu.jpg',
        'material': 'PETG Carbon Black + Difusor Translúcido',
        'dimensoes': '24x8x1,5cm (Fixação magnética)',
        'peso_estimado': '210g',
        'prazo_producao': '4 a 6 dias úteis',
        'descricao_curta': 'Painel decorativo magnético em camadas 3D para cobrir a lateral da fonte (PSU shroud) dentro do gabinete.',
        'descricao': (
            'Esconda frestas e personalize a tampa da fonte do seu gabinete aquário ou mid-tower sem precisar furar nada! '
            'O painel conta com ímãs embutidos na parte traseira que aderem instantaneamente ao chassi metálico do PC.\n\n'
            'Camada interna difusora leitosa preparada para brilhar com a iluminação já existente no seu gabinete.'
        ),
        'destaques_lista': (
            'Instalação magnética sem ferramentas em 5 segundos.\n'
            'Compatível com gabinetes aquário (Lian Li, Redragon, Rise Mode, Corsair, NZXT).\n'
            'Você pode escolher um nick ou símbolo personalizado nas observações do pedido.\n'
            'Acabamento fosco antirreflexo que valoriza o vidro temperado.'
        ),
        'galeria': [
            ('img/produtos/kit-gabinete-gpu.jpg', 'Linha de mods 3D para interior de gabinete'),
            ('img/produtos/decor-gabinete-grills.jpg', 'Detalhes em roxo metálico e preto fosco'),
        ],
        'avaliacoes': [
            ('Vinícius A.', 5, 'Pedi com meu nick gamer gravado e cobriu perfeitamente o vão do shroud do meu gabinete aquário.', 'Há 2 semanas'),
        ],
    },

    # --- SUPORTES DE PLACA DE VÍDEO (3) ---
    {
        'nome': 'Suporte de Placa de Vídeo (GPU) Titã Atlas Esculpido em 3D',
        'slug': 'suporte-placa-de-video-gpu-tita-atlas-3d',
        'sku': 'AND-GPU-022',
        'categoria_slug': 'suportes',
        'franquia': 'Mitologia & PC Modding',
        'tema_vitrine': 'gabinetes',
        'subtema': 'jogo',
        'tipo_peca': 'suportes',
        'preco': Decimal('129.90'),
        'desconto_percentual': 18,
        'badge': 'BEST-SELLER',
        'destaque_novidade': True,
        'recem_lancado': True,
        'nota_media': Decimal('5.0'),
        'total_avaliacoes': 64,
        'imagem_static': 'img/produtos/suporte-gpu-atlas.jpg',
        'material': 'PETG Estrutural + Eixo Roscado de Precisão',
        'tinta_usada': 'Pátina Bronze Antigo Escovado à Mão + Verniz Fosco',
        'dimensoes': 'Altura regulável de 6,5cm a 13,5cm',
        'peso_estimado': '240g',
        'prazo_producao': '3 a 5 dias úteis',
        'descricao_curta': 'O Titã Atlas sustentando o peso da sua RTX ou Radeon com coluna roscada ajustável e topo emborrachado.',
        'descricao': (
            'Proteja o slot PCI-Express da sua placa-mãe com arte e engenharia! Esculpido com anatomia clássica detalhada, '
            'o Titã Atlas ajoelhado trabalha em conjunto com uma coluna traseira roscada milimétrica que permite ajustar '
            'a altura exata entre 65 mm e 135 mm.\n\n'
            'A plataforma superior possui tapete de EVA antiderrapante que apoia a carcaça da GPU sem encostar nas ventoinhas.'
        ),
        'destaques_lista': (
            'Regulagem milimétrica por rosca oculta (de 6,5 cm até 13,5 cm de altura).\n'
            'Pintura artesanal em bronze envelhecido sobre fundo preto obsidiana.\n'
            'Plataforma superior revestida em borracha macia antivibração.\n'
            'Suporta com folga placas triple-fan pesadas (RTX 4070/4080/4090 e RX 7800/7900).'
        ),
        'galeria': [
            ('img/produtos/suporte-gpu-atlas.jpg', 'Suporte de Placa de Vídeo Titã Atlas em Bronze'),
            ('img/produtos/kit-gabinete-gpu.jpg', 'Comparativo de suportes de GPU Andrômeda'),
        ],
        'avaliacoes': [
            ('Alexandre P.', 5, 'De longe o suporte de GPU mais bonito que já vi! Parece metal fundido de verdade dentro do gabinete.', 'Há 2 dias'),
            ('Eduarda F.', 5, 'A rosca atrás do Atlas facilita demais deixar a placa 100% nivelada no nível bolha.', 'Há 1 semana'),
        ],
    },
    {
        'nome': 'Suporte de Placa de Vídeo (GPU) Dragão & Cristais Difusores RGB',
        'slug': 'suporte-placa-de-video-gpu-dragao-cristal-rgb',
        'sku': 'AND-GPU-023',
        'categoria_slug': 'suportes',
        'franquia': 'Fantasia & Setup RGB',
        'tema_vitrine': 'gabinetes',
        'subtema': 'anime',
        'tipo_peca': 'suportes',
        'preco': Decimal('144.90'),
        'desconto_percentual': 15,
        'badge': 'DIFUSOR RGB',
        'destaque_novidade': False,
        'recem_lancado': True,
        'nota_media': Decimal('4.9'),
        'total_avaliacoes': 37,
        'imagem_static': 'img/produtos/suporte-gpu-dragao.jpg',
        'material': 'PETG Fosco + Cristais Translúcidos',
        'dimensoes': 'Altura regulável de 7,5cm a 14cm',
        'peso_estimado': '220g',
        'prazo_producao': '4 a 6 dias úteis',
        'descricao_curta': 'Pilar de dragão enrolado em cristais translúcidos que captam e difundem a luz RGB do seu gabinete.',
        'descricao': (
            'Projetado para setups com iluminação ARGB! O corpo escamoso do dragão envolve cristais impressos em polímero '
            'translúcido violeta e ciano que absorvem e espalham o brilho dos fans e da própria placa de vídeo.\n\n'
            'Conta com base magnética de neodímio para ficar firme no fundo do gabinete mesmo durante transporte.'
        ),
        'destaques_lista': (
            'Cristais translúcidos que brilham intensamente com a luz interna do PC.\n'
            'Base com ímã embutido + borracha para fixação firme no chassi.\n'
            'Pino superior telescópico com ajuste fino de altura.\n'
            'Resistência térmica garantida para uso contínuo em PCs gamer.'
        ),
        'galeria': [
            ('img/produtos/suporte-gpu-dragao.jpg', 'Suporte GPU Dragão com Cristais Translúcidos'),
            ('img/produtos/suporte-gpu-atlas.jpg', 'Linha de Suportes de Placa de Vídeo 3D'),
        ],
        'avaliacoes': [
            ('Guilherme Z.', 5, 'Os cristais pegam a luz dos fans de baixo do meu gabinete aquário e parecem acesos por dentro!', 'Há 6 dias'),
        ],
    },
    {
        'nome': 'Suporte de Placa de Vídeo (GPU) Pilar Mecha Telescópico Magnético',
        'slug': 'suporte-placa-de-video-gpu-pilar-mecha-telescopico',
        'sku': 'AND-GPU-024',
        'categoria_slug': 'suportes',
        'franquia': 'Sci-Fi Mecha Hardware',
        'tema_vitrine': 'gabinetes',
        'subtema': 'jogo',
        'tipo_peca': 'suportes',
        'preco': Decimal('109.90'),
        'desconto_percentual': 20,
        'badge': 'COMPACTO',
        'destaque_novidade': False,
        'recem_lancado': True,
        'nota_media': Decimal('4.9'),
        'total_avaliacoes': 28,
        'imagem_static': 'img/produtos/kit-gabinete-gpu.jpg',
        'material': 'PETG Carbon & Roxo Metálico',
        'dimensoes': 'Diâmetro 3,8cm • Altura 7cm a 14,5cm',
        'peso_estimado': '145g',
        'prazo_producao': '2 a 4 dias úteis',
        'descricao_curta': 'Design industrial mecha minimalista para quem busca sustentação discreta, firme e precisa para a GPU.',
        'descricao': (
            'Ideal para gabinetes compactos ou setups minimalistas onde espaço entre os fans inferiores é precioso. '
            'Com apenas 3,8 cm de base magnética, este pilar telescópico trava na altura desejada por contraporca '
            'serrilhada suave.'
        ),
        'destaques_lista': (
            'Ocupa mínimo espaço: cabe até entre ventoinhas inferiores de gabinetes aquário.\n'
            'Trava mecânica por anel roscado que não cede com o tempo.\n'
            'Ímã de neodímio na base + almofada superior protetora.\n'
            'Visual futurista inspirado em pistões hidráulicos mecha.'
        ),
        'galeria': [
            ('img/produtos/kit-gabinete-gpu.jpg', 'Pilar Mecha Telescópico em preto e roxo'),
        ],
        'avaliacoes': [
            ('Marcelo T.', 5, 'Coube certinho na borda entre dois fans de 120mm embaixo da GPU. Solução limpa e muito bonita!', 'Há 2 semanas'),
        ],
    },

    # --- MAQUETES (3) ---
    {
        'nome': 'Maquete Tática 3D Bomb Site Dust II — Counter-Strike 2',
        'slug': 'maquete-tatica-3d-bombsite-dust2-cs2',
        'sku': 'AND-MAQ-025',
        'categoria_slug': 'dioramas',
        'franquia': 'Counter-Strike 2',
        'tema_vitrine': 'games',
        'subtema': 'cs',
        'tipo_peca': 'maquetes',
        'preco': Decimal('379.00'),
        'desconto_percentual': 15,
        'badge': 'MAQUETE',
        'destaque_novidade': False,
        'recem_lancado': True,
        'nota_media': Decimal('5.0'),
        'total_avaliacoes': 31,
        'imagem_static': 'img/produtos/maquete-dust2-cs.jpg',
        'dimensoes': '26x24x16cm',
        'peso_estimado': '1,1kg',
        'prazo_producao': '6 a 8 dias úteis',
        'descricao_curta': 'Reprodução arquitetônica em escala do pátio clássico de Dust II com arcos, escadaria, caixas e barris.',
        'descricao': (
            'O mapa mais lendário da história dos FPS transformado em uma maquete arquitetônica de colecionador! '
            'Cada parede de arenito desgastado, arco, porta dupla, caixas de madeira empilhadas e tambores metálicos '
            'é impresso separadamente e pintado à mão com pigmentos terrosos e verniz fosco.\n\n'
            'Montada sobre base chanfrada preta elegante pronta para exposição.'
        ),
        'destaques_lista': (
            'Textura realista de reboco árido, madeira envelhecida e areia cenográfica.\n'
            'Base expositora chanfrada em preto acetinado inclusa.\n'
            'Proporção perfeita para expor sozinha ou com mini operadores táticos.\n'
            'Peça obrigatória para veteranos de CS 1.6, CS:GO e CS 2.'
        ),
        'galeria': [
            ('img/produtos/maquete-dust2-cs.jpg', 'Maquete Arquitetônica Bomb Site Dust II'),
            ('img/produtos/cs2-operador.jpg', 'Coleção Counter-Strike 2 Andrômeda'),
        ],
        'avaliacoes': [
            ('João " FalleN Fan"', 5, 'Jogo Dust 2 há 15 anos e ter esse cenário na minha estante é nostalgia pura. Riqueza absurda de detalhes!', 'Há 5 dias'),
        ],
    },
    {
        'nome': 'Maquete Arquitetônica 3D Fortaleza & Castelo Gótico na Montanha',
        'slug': 'maquete-arquitetonica-3d-castelo-gotico-montanha',
        'sku': 'AND-MAQ-026',
        'categoria_slug': 'dioramas',
        'franquia': 'Arquitetura & Fantasia Sombria',
        'tema_vitrine': 'personalizados',
        'subtema': 'serie',
        'tipo_peca': 'maquetes',
        'preco': Decimal('449.00'),
        'desconto_percentual': 16,
        'badge': 'ALTA PRECISÃO',
        'destaque_novidade': False,
        'recem_lancado': True,
        'nota_media': Decimal('4.9'),
        'total_avaliacoes': 23,
        'imagem_static': 'img/produtos/maquete-castelo-3d.jpg',
        'tipo_impressao': 'FDM Bico 0.2mm Micro-Detalhe',
        'dimensoes': '28x28x24cm',
        'peso_estimado': '1,35kg',
        'prazo_producao': '7 a 10 dias úteis',
        'descricao_curta': 'Maquete monumental com dezenas de torres góticas, pontes de pedra, pinheiros em escala e penhasco rochoso.',
        'descricao': (
            'Impressa com bico de micro-precisão (0.2mm) para capturar janelas ogivais, ameias, telhados íngremes '
            'e pontes suspensas sobre o penhasco. Recebe pintura em camadas de ardósia, granito e vegetação alpina '
            'em miniatura aplicada manualmente.'
        ),
        'destaques_lista': (
            'Impressão com bico 0.2mm: micro-detalhes arquitetônicos impressionantes.\n'
            'Vegetação cenográfica em escala aplicada pinheiro por pinheiro.\n'
            'Base circular de exibição inclusa.\n'
            'Inspirada nos grandes castelos de Dark Souls, Elden Ring e literatura gótica.'
        ),
        'galeria': [
            ('img/produtos/maquete-castelo-3d.jpg', 'Maquete Castelo Gótico na Montanha'),
            ('img/personalizados-ex1.webp', 'Detalhamento de maquetes em escala'),
        ],
        'avaliacoes': [
            ('Prof. Eduardo H.', 5, 'Comprei para minha biblioteca pessoal e todo visitante passa minutos olhando cada pontezinha e torre!', 'Há 2 semanas'),
        ],
    },
    {
        'nome': 'Maquete Cenográfica Templo & Ruínas Antigas com Vegetação 3D',
        'slug': 'maquete-cenografica-templo-ruinas-antigas-3d',
        'sku': 'AND-MAQ-027',
        'categoria_slug': 'dioramas',
        'franquia': 'Mundos Fantásticos',
        'tema_vitrine': 'personalizados',
        'subtema': 'filme',
        'tipo_peca': 'maquetes',
        'preco': Decimal('359.00'),
        'desconto_percentual': 14,
        'badge': 'CENÁRIO',
        'destaque_novidade': False,
        'recem_lancado': True,
        'nota_media': Decimal('4.8'),
        'total_avaliacoes': 17,
        'imagem_static': 'img/personalizados-ex2.webp',
        'dimensoes': '25x22x20cm',
        'peso_estimado': '980g',
        'prazo_producao': '6 a 8 dias úteis',
        'descricao_curta': 'Cenário completo em escala para exposição de colecionáveis, fotografia toy-art ou decoração temática.',
        'descricao': (
            'Maquete versátil que funciona tanto como peça decorativa autônoma quanto como palco fotográfico para '
            'suas action figures de 15 a 20 cm. Construída com colunas esculpidas, escadarias quebradas e folhagens realistas.'
        ),
        'destaques_lista': (
            'Escala compatível para ambientar figures colecionáveis na estante.\n'
            'Pintura realista com pigmentos minerais e musgo natural estabilizado.\n'
            'Estrutura sólida e leve para prateleiras de vidro ou madeira.\n'
            'Disponível com iluminação interna opcional na variante Premium + LED.'
        ),
        'galeria': [
            ('img/personalizados-ex2.webp', 'Maquete Cenográfica Iluminada'),
            ('img/produtos/maquete-castelo-3d.jpg', 'Acabamento de rocha e arquitetura 3D'),
        ],
        'avaliacoes': [
            ('Otávio ToyPhoto', 5, 'Uso para fotografar minhas action figures e a profundidade das pedras fica realista até em lente macro!', 'Há 3 semanas'),
        ],
    },

    # --- MÁSCARAS E COSPLAY (3) ---
    {
        'nome': 'Máscara Cosplay Oni Samurai Cyberpunk — Escala 1:1 com Pedestal',
        'slug': 'mascara-cosplay-oni-samurai-cyberpunk-1-1',
        'sku': 'AND-COS-028',
        'categoria_slug': 'mascaras',
        'franquia': 'Cyberpunk & Cultura Japonesa',
        'tema_vitrine': 'games',
        'subtema': 'valorant',
        'tipo_peca': 'mascaras',
        'preco': Decimal('279.00'),
        'desconto_percentual': 15,
        'badge': 'VESTÍVEL 1:1',
        'destaque_novidade': True,
        'recem_lancado': True,
        'nota_media': Decimal('5.0'),
        'total_avaliacoes': 43,
        'imagem_static': 'img/produtos/mascara-oni-cyberpunk.jpg',
        'material': 'PLA+ Toughened + Tiras Elásticas Reguláveis + EVA',
        'dimensoes': '19x16x17cm (Meia-face adulta ajustável)',
        'peso_estimado': '340g',
        'prazo_producao': '4 a 6 dias úteis',
        'descricao_curta': 'Máscara meia-face Oni Samurai com presas metálicas prateadas/douradas, tiras táticas e suporte de mesa.',
        'descricao': (
            'Visual agressivo e acabamento de cinema! Esta máscara meia-face Oni Samurai combina placas blindadas '
            'cyberpunk em preto fosco e vermelho carmesim com presas esculpidas pintadas em prata e ouro metálico.\n\n'
            'Internamente possui pontos de espuma EVA anatômica e fivelas com elástico regulável para uso confortável '
            'em eventos, sessões de fotos ou airsoft recreativo (uso cenográfico), além de pedestal expositor incluso!'
        ),
        'destaques_lista': (
            'Acompanha tiras elásticas com fivelas de engate rápido + pedestal de exposição.\n'
            'Canais discretos de ventilação junto às presas para respirar sem abafar.\n'
            'Acolchoamento interno higiênico em EVA macio.\n'
            'Apenas 340g: super confortável para usar por horas em eventos.'
        ),
        'galeria': [
            ('img/produtos/mascara-oni-cyberpunk.jpg', 'Máscara Oni Samurai Cyberpunk no pedestal'),
            ('img/produtos/quadro-katana-led.jpg', 'Linha Samurai Cyberpunk Andrômeda'),
        ],
        'avaliacoes': [
            ('Kauê Cosplay', 5, 'Levíssima no rosto, não machuca o nariz por causa do EVA interno e as presas metálicas chamam muita atenção!', 'Há 4 dias'),
            ('Amanda V.', 5, 'Comprei para decorar meu setup junto com o quadro Oni LED e ficou um conjunto surreal.', 'Há 2 semanas'),
        ],
    },
    {
        'nome': 'Máscara Tática Crânio Operador Warzone — Cosplay Escala 1:1',
        'slug': 'mascara-tatica-cranio-warzone-cosplay-1-1',
        'sku': 'AND-COS-029',
        'categoria_slug': 'mascaras',
        'franquia': 'Call of Duty: Warzone',
        'tema_vitrine': 'games',
        'subtema': 'cod',
        'tipo_peca': 'mascaras',
        'preco': Decimal('319.00'),
        'desconto_percentual': 16,
        'badge': 'COSPLAY',
        'destaque_novidade': False,
        'recem_lancado': True,
        'nota_media': Decimal('4.9'),
        'total_avaliacoes': 30,
        'imagem_static': 'img/banner-andromeda-3.jpg',
        'material': 'PLA+ Impact Resistant + Tela Metálica Ocular',
        'dimensoes': '20x23x27cm (Tamanho Real 1:1)',
        'peso_estimado': '540g',
        'prazo_producao': '5 a 7 dias úteis',
        'descricao_curta': 'Réplica vestível de crânio tático militar em preto fosco e aço escovado com suporte vertical incluso.',
        'descricao': (
            'Inspirada nos capacetes e máscaras táticas dos operadores de elite de Warzone, esta peça em escala 1:1 '
            'apresenta mandíbula esculpida com desgaste metálico realista (battle-damaged), cintas ajustáveis de 4 pontos '
            'e suporte vertical minimalista para exibição.'
        ),
        'destaques_lista': (
            'Pintura battle-damaged em aço escovado e grafite tático fosco.\n'
            'Cinta elástica de 4 pontas para ajuste firme em qualquer tamanho adulto.\n'
            'Acompanha suporte vertical preto para exibir na bancada gamer.\n'
            'Interior lixado e acolchoado nos pontos de apoio da testa e maçãs do rosto.'
        ),
        'galeria': [
            ('img/banner-andromeda-3.jpg', 'Máscara Crânio Tático em exposição'),
            ('img/produtos/ghost-cod.jpg', 'Inspiração Task Force 141 Warzone'),
        ],
        'avaliacoes': [
            ('Sérgio M.', 5, 'O efeito de metal arranhado na pintura parece aço de verdade! Fica imponente demais na mesa.', 'Há 1 semana'),
        ],
    },
    {
        'nome': 'Capacete Cosplay Herói Blindado Vermelho & Ouro — Escala 1:1 Magnético',
        'slug': 'capacete-cosplay-heroi-blindado-escala-1-1',
        'sku': 'AND-COS-030',
        'categoria_slug': 'mascaras',
        'franquia': 'Marvel Comics',
        'tema_vitrine': 'comics',
        'subtema': 'marvel',
        'tipo_peca': 'mascaras',
        'preco': Decimal('459.00'),
        'desconto_percentual': 15,
        'badge': 'PRO COSPLAY',
        'destaque_novidade': False,
        'recem_lancado': True,
        'nota_media': Decimal('4.9'),
        'total_avaliacoes': 25,
        'imagem_static': 'img/produtos/mascara-mercenaria.jpg',
        'material': 'PLA+ Automotivo + 12 Ímãs de Neodímio',
        'tinta_usada': 'Pintura Automotiva Vermelho Metálico & Ouro Champanhe',
        'dimensoes': '22x26x30cm (Circunferência até 61cm)',
        'peso_estimado': '780g',
        'prazo_producao': '6 a 9 dias úteis',
        'descricao_curta': 'Capacete completo em escala 1:1 com faceplate frontal destacável por ímãs e opção de olhos iluminados.',
        'descricao': (
            'Peça de destaque para colecionadores da Marvel e cosplayers exigentes! Dividido em calota traseira, '
            'protetor de queixo e faceplate frontal unidos por ímãs de neodímio, permitindo vestir com praticidade '
            'ou exibir fechado no pedestal.'
        ),
        'destaques_lista': (
            'Abertura prática por ímãs de neodímio de alta tração.\n'
            'Acabamento liso com primer automotivo e verniz protetor.\n'
            'Na opção "Premium + LED", inclui visor ocular iluminado com chave liga/desliga interna.\n'
            'Pedestal reforçado incluso.'
        ),
        'galeria': [
            ('img/produtos/mascara-mercenaria.jpg', 'Acabamento 1:1 de capacetes Marvel no estúdio'),
            ('img/produtos/mascara-oni-cyberpunk.jpg', 'Detalhe de acabamento interno e suporte'),
        ],
        'avaliacoes': [
            ('Diego Stark', 5, 'Peguei a versão com LED nos olhos e virou o centro das atenções da minha sala!', 'Há 2 semanas'),
        ],
    },

    # --- ACTION FIGURES (2) ---
    {
        'nome': 'Jett Valorant — Action Figure 3D com Kunais & Vórtice de Vento',
        'slug': 'jett-valorant-action-figure-3d-kunais-vento',
        'sku': 'AND-FIG-031',
        'categoria_slug': 'figures',
        'franquia': 'Valorant',
        'tema_vitrine': 'games',
        'subtema': 'valorant',
        'tipo_peca': 'figures',
        'preco': Decimal('469.00'),
        'desconto_percentual': 15,
        'badge': 'LANÇAMENTO',
        'destaque_novidade': True,
        'recem_lancado': True,
        'nota_media': Decimal('5.0'),
        'total_avaliacoes': 39,
        'imagem_static': 'img/produtos/figure-jett-vento.jpg',
        'material': 'PLA Premium + Espirais de Vento Translúcidas',
        'dimensoes': '23x22x46cm',
        'peso_estimado': '1,05kg',
        'prazo_producao': '5 a 7 dias úteis',
        'descricao_curta': 'A duelista mais ágil de Valorant flutuando sobre lâminas translúcidas de vento com suas Kunais da Tormenta.',
        'descricao': (
            'Dinâmica, leve e impressionante de qualquer ângulo! Esta escultura 3D captura Jett em pleno salto aéreo '
            'sustentada por espirais translúcidas em azul-ciano e branco que simulam suas correntes ascendentes.\n\n'
            'Cada kunai, dobra do colete azul-marinho e mecha dos cabelos prateados recebe pintura manual de precisão.'
        ),
        'destaques_lista': (
            'Efeito de vento esculpido em material translúcido ciano de alto impacto visual.\n'
            'Pose aérea dinâmica com centro de gravidade perfeitamente balanceado na base.\n'
            'Kunais da habilidade suprema Tormenta de Aço ricas em detalhes metálicos.\n'
            'Combina perfeitamente com iluminação LED na base.'
        ),
        'galeria': [
            ('img/produtos/figure-jett-vento.jpg', 'Action Figure Jett Valorant sobre vórtice de vento'),
            ('img/produtos/jinx-lol.jpg', 'Coleção Riot Games (Valorant & League of Legends)'),
        ],
        'avaliacoes': [
            ('Bia Radiant', 5, 'Main Jett desde o beta e finalmente achei uma estátua à altura! O efeito translúcido do vento é lindo demais.', 'Há 3 dias'),
            ('Lucas W.', 5, 'A sensação de movimento dessa peça na estante é impressionante, acabamento impecável.', 'Há 1 semana'),
        ],
    },
    {
        'nome': 'Guardião Noturno Edição Sombria — Action Figure 3D Colecionador',
        'slug': 'guardiao-noturno-edicao-sombria-action-figure-3d',
        'sku': 'AND-FIG-032',
        'categoria_slug': 'figures',
        'franquia': 'Quadrinhos & Heróis Sombrios',
        'tema_vitrine': 'comics',
        'subtema': 'dc',
        'tipo_peca': 'figures',
        'preco': Decimal('489.00'),
        'desconto_percentual': 15,
        'badge': 'EDIÇÃO BLACK',
        'destaque_novidade': False,
        'recem_lancado': True,
        'nota_media': Decimal('4.9'),
        'total_avaliacoes': 27,
        'imagem_static': 'img/produtos/batman-gargula.jpg',
        'tinta_usada': 'Preto Obsidiana + Grafite Metálico + Sombreamento Azul Noturno',
        'dimensoes': '26x24x50cm',
        'peso_estimado': '1,35kg',
        'prazo_producao': '6 a 8 dias úteis',
        'descricao_curta': 'Variante especial Stealth Black com pintura metálica noturna e base arquitetônica gótica.',
        'descricao': (
            'Edição especial com esquema de pintura "Stealth Midnight", combinando três tonalidades distintas de preto '
            '(fosco profundo na capa, acetinado no traje e grafite metálico nas placas de armadura) com reflexos '
            'sutis de luar azulado nas arestas.'
        ),
        'destaques_lista': (
            'Técnica avançada de pintura em 3 texturas de preto (fosco, acetinado e metálico).\n'
            'Realce de bordas em azul-luar (edge highlighting) feito no pincel fino.\n'
            'Base arquitetônica texturizada com peso reforçado.\n'
            'Série numerada para fãs de heróis sombrios.'
        ),
        'galeria': [
            ('img/produtos/batman-gargula.jpg', 'Estátua Edição Sombria em base gótica'),
            ('img/banner-andromeda-1.jpg', 'Esculturas 3D padrão colecionador Andrômeda'),
        ],
        'avaliacoes': [
            ('Fernando C.', 5, 'O contraste entre o fosco da capa e o brilho metálico da armadura pessoalmente é espetacular.', 'Há 1 semana'),
        ],
    },
    # ==================== MAIS 20 PRODUTOS (#33 a #52) ====================
    # --- QUADROS 3D (#33 a #35) ---
    {
        'nome': 'Quadro Escultura 3D Dragão Imperial Oriental com Backlight LED',
        'slug': 'quadro-escultura-3d-dragao-imperial-oriental-led',
        'sku': 'AND-QDR-033',
        'categoria_slug': 'quadros',
        'franquia': 'Mitologia Oriental',
        'tema_vitrine': 'gabinetes',
        'subtema': 'anime',
        'tipo_peca': 'quadros',
        'preco': Decimal('279.90'),
        'desconto_percentual': 16,
        'badge': 'LED INCLUSO',
        'destaque_novidade': True,
        'recem_lancado': True,
        'nota_media': Decimal('5.0'),
        'total_avaliacoes': 36,
        'imagem_static': 'img/produtos/quadro-dragao-led.jpg',
        'material': 'PLA+ Esculpido em Camadas + Fita LED Roxo USB',
        'tinta_usada': 'Ouro Antigo Escovado + Obsidiana + Violeta Metálico',
        'dimensoes': '35x35x6cm',
        'peso_estimado': '920g',
        'prazo_producao': '5 a 7 dias úteis',
        'descricao_curta': 'Dragão imperial serpenteando entre nuvens em alto-relevo 3D com iluminação LED interna oculta.',
        'descricao': (
            'Uma obra de arte tridimensional que impressiona acesa ou apagada. O dragão oriental emerge das nuvens '
            'esculpidas em múltiplas camadas dentro da moldura shadow-box preta fosca, recebendo pátina manual '
            'em ouro envelhecido escama por escama.\n\n'
            'A iluminação LED interna cria profundidade dramática nas nuvens e realça os reflexos metálicos na parede.'
        ),
        'destaques_lista': (
            'Escamas e garras esculpidas em alto-relevo projetado para fora do quadro.\n'
            'Iluminação LED USB 5V de baixo consumo embutida na moldura.\n'
            'Pintura artesanal em ouro imperial sobre fundo preto profundo.\n'
            'Pronto para pendurar na parede ou apoiar em aparadores e setups.'
        ),
        'galeria': [
            ('img/produtos/quadro-dragao-led.jpg', 'Quadro 3D Dragão Imperial com LED aceso'),
            ('img/produtos/quadro-katana-led.jpg', 'Linha de Quadros Shadow-Box LED Andrômeda'),
        ],
        'avaliacoes': [
            ('Renato Y.', 5, 'O ouro envelhecido nas escamas com a luz roxa acesa à noite deixa a sala com clima de cinema!', 'Há 3 dias'),
            ('Helena M.', 5, 'Acabamento impecável, zero fios aparentes quando apoiado no rack.', 'Há 2 semanas'),
        ],
    },
    {
        'nome': 'Quadro 3D Alto-Relevo Elmo Caçador Galáctico em Prata Beskar',
        'slug': 'quadro-3d-alto-relevo-elmo-cacador-galactico',
        'sku': 'AND-QDR-034',
        'categoria_slug': 'quadros',
        'franquia': 'Sci-Fi Galáctico',
        'tema_vitrine': 'filmes',
        'subtema': 'serie',
        'tipo_peca': 'quadros',
        'preco': Decimal('239.90'),
        'desconto_percentual': 15,
        'badge': 'SCI-FI 3D',
        'destaque_novidade': False,
        'recem_lancado': True,
        'nota_media': Decimal('4.9'),
        'total_avaliacoes': 22,
        'imagem_static': 'img/produtos/quadro-katana-led.jpg',
        'tinta_usada': 'Cromo Acetinado Beskar + Grafite Espacial',
        'dimensoes': '30x38x5cm',
        'peso_estimado': '780g',
        'prazo_producao': '4 a 6 dias úteis',
        'descricao_curta': 'Quadro em caixa profunda com silhueta tridimensional de elmo espacial em acabamento metálico escovado.',
        'descricao': (
            'Homenagem às grandes sagas espaciais em formato de quadro escultural! O relevo frontal projeta o visor em T '
            'com pintura automotiva prata escovada que reflete suavemente a iluminação do ambiente.'
        ),
        'destaques_lista': (
            'Pintura metálica efeito aço espacial escovado de alto realismo.\n'
            'Moldura reforçada em PLA+ preto acetinado.\n'
            'Excelente opção para compor galeria de quadros geek acima do setup.\n'
            'Leveza ideal para fixação sem furar parede (compatível com fita dupla-face forte).'
        ),
        'galeria': [
            ('img/produtos/quadro-katana-led.jpg', 'Estrutura Shadow-Box com relevo metálico'),
            ('img/produtos/capacete-beskar-cosplay.jpg', 'Textura metálica Beskar aplicada na linha Sci-Fi'),
        ],
        'avaliacoes': [
            ('Filipe S.', 5, 'Combinei com outros dois quadros 3D no meu home office e todo mundo acha que é metal verdadeiro.', 'Há 1 semana'),
        ],
    },
    {
        'nome': 'Quadro 3D Arsenal Lendário dos Games — Relíquias em Relevo',
        'slug': 'quadro-3d-arsenal-lendario-games-relevo',
        'sku': 'AND-QDR-035',
        'categoria_slug': 'quadros',
        'franquia': 'Clássicos dos Games',
        'tema_vitrine': 'games',
        'subtema': 'god',
        'tipo_peca': 'quadros',
        'preco': Decimal('249.90'),
        'desconto_percentual': 14,
        'badge': 'COLEÇÃO',
        'destaque_novidade': False,
        'recem_lancado': True,
        'nota_media': Decimal('4.9'),
        'total_avaliacoes': 28,
        'imagem_static': 'img/produtos/quadro-mapa-3d.jpg',
        'dimensoes': '34x34x4,5cm',
        'peso_estimado': '740g',
        'prazo_producao': '5 a 7 dias úteis',
        'descricao_curta': 'Expositor mural em alto-relevo reunindo réplicas em miniatura de armas e brasões icônicos dos RPGs.',
        'descricao': (
            'Inspirado nos quadros de troféus de guildas e salas de armas, este painel emoldurado traz mini réplicas '
            'esculpidas em 3D fixadas sobre fundo texturizado de ardósia negra com detalhes rúnicos.'
        ),
        'destaques_lista': (
            'Múltiplas peças impressas separadamente e montadas manualmente no painel.\n'
            'Contraste rico entre prata, bronze, aço rúnico e fundo preto fosco.\n'
            'Presente certeiro para fãs de RPGs de ação e aventura.\n'
            'Acompanha kit de fixação completo.'
        ),
        'galeria': [
            ('img/produtos/quadro-mapa-3d.jpg', 'Painel 3D em moldura preta fosca'),
            ('img/produtos/kratos-gow.jpg', 'Inspiração rúnica da linha Games 3D'),
        ],
        'avaliacoes': [
            ('Gustavo R.', 5, 'Muito criativo e super bem pintado, dá uma textura incrível para a parede lisa do quarto.', 'Há 2 semanas'),
        ],
    },

    # --- PERSONALIZADOS (#36 a #38) ---
    {
        'nome': 'Luminária & Brasão 3D Gamer LED de Mesa Personalizado (Nick / Clã)',
        'slug': 'luminaria-brasao-3d-gamer-led-personalizado',
        'sku': 'AND-PRS-036',
        'categoria_slug': 'personalizados',
        'franquia': 'Streamers & Setup Custom',
        'tema_vitrine': 'personalizados',
        'subtema': 'personalizado',
        'tipo_peca': 'personalizados',
        'preco': Decimal('159.90'),
        'desconto_percentual': 18,
        'badge': 'SEU NICK / LOGO',
        'destaque_novidade': True,
        'recem_lancado': True,
        'nota_media': Decimal('5.0'),
        'total_avaliacoes': 45,
        'imagem_static': 'img/produtos/luminaria-nick-gamer.jpg',
        'material': 'PLA Carbon Black + Canais Difusores LED Violeta/Ouro',
        'dimensoes': '22x9x24cm (Conexão USB)',
        'peso_estimado': '410g',
        'prazo_producao': '4 a 7 dias úteis',
        'descricao_curta': 'Luminária escultural 3D com o símbolo do seu canal, clã ou gamertag iluminada em dois tons.',
        'descricao': (
            'Destaque sua identidade visual na mesa ou no cenário das suas lives! Produzimos luminárias 3D multicamadas '
            'com canais difusores internos que distribuem a luz de forma homogênea, sem pontos estourados na câmera.\n\n'
            'Basta informar seu nick, ícone preferido (lobo, dragão, galáxia, caveira, etc.) ou enviar sua logo vetorial!'
        ),
        'destaques_lista': (
            'Personalização completa de emblema, nick e cor do LED interno.\n'
            'Difusão suave pensada para não estourar o foco de webcams e câmeras.\n'
            'Alimentação prática via qualquer porta USB do PC ou carregador.\n'
            'Base hexagonal estável com passa-fio traseiro embutido.'
        ),
        'galeria': [
            ('img/produtos/luminaria-nick-gamer.jpg', 'Luminária Escultural 3D Gamer LED na bancada'),
            ('img/produtos/trofeu-esports-3d.jpg', 'Linha personalizada para streamers e torneios'),
        ],
        'avaliacoes': [
            ('Twitch_Vortex', 5, 'Mandaram o layout antes para eu aprovar e ficou exatamente igual à logo do meu canal!', 'Há 4 dias'),
            ('Marina G.', 5, 'Luz super aconchegante na mesa à noite, acabamento preto carbono zero defeitos.', 'Há 2 semanas'),
        ],
    },
    {
        'nome': 'Escultura 3D Personalizada do Seu Pet Pintada à Mão por Foto',
        'slug': 'escultura-3d-personalizada-seu-pet-pintada',
        'sku': 'AND-PRS-037',
        'categoria_slug': 'personalizados',
        'franquia': 'Pets & Memórias Afetivas',
        'tema_vitrine': 'personalizados',
        'subtema': 'personalizado',
        'tipo_peca': 'personalizados',
        'preco': Decimal('259.90'),
        'desconto_percentual': 15,
        'badge': 'FEITO POR FOTO',
        'destaque_novidade': False,
        'recem_lancado': True,
        'nota_media': Decimal('5.0'),
        'total_avaliacoes': 39,
        'imagem_static': 'img/personalizados-ex3.webp',
        'dimensoes': '14x14x18cm (Com base e plaqueta com nome)',
        'peso_estimado': '460g',
        'prazo_producao': '7 a 11 dias úteis',
        'descricao_curta': 'Eternize seu cachorro, gato ou pet querido em uma escultura 3D fiel às manchinhas e expressão dele.',
        'descricao': (
            'A partir de 4 a 6 fotos do seu pet enviadas pelo WhatsApp após o pedido, modelamos/adaptamos a raça e postura '
            'e realizamos a pintura artesanal reproduzindo cada manchinha da pelagem, cor dos olhos e coleira.\n\n'
            'Acompanha base circular com o nome do pet gravado em alto-relevo.'
        ),
        'destaques_lista': (
            'Pintura 100% personalizada reproduzindo pelagem, manchas e coleira reais.\n'
            'Base com plaqueta em relevo trazendo o nome do seu pet.\n'
            'Envio de fotos da pintura para sua aprovação antes do verniz final.\n'
            'Homenagem emocionante e presente inesquecível para quem ama animais.'
        ),
        'galeria': [
            ('img/personalizados-ex3.webp', 'Acabamento artesanal de esculturas personalizadas'),
        ],
        'avaliacoes': [
            ('Cláudia N.', 5, 'Fizeram até a manchinha branca na pata esquerda do meu caramelo! Chorei de emoção quando abri a caixa.', 'Há 1 semana'),
        ],
    },
    {
        'nome': 'Kit 10x Brasões & Miniaturas 3D Personalizadas para Eventos e Equipes',
        'slug': 'kit-10-brasoes-miniaturas-3d-personalizadas-eventos',
        'sku': 'AND-PRS-038',
        'categoria_slug': 'personalizados',
        'franquia': 'Corporativo Geek & Guildas',
        'tema_vitrine': 'personalizados',
        'subtema': 'personalizado',
        'tipo_peca': 'personalizados',
        'preco': Decimal('199.90'),
        'desconto_percentual': 20,
        'badge': 'KIT 10 UNID.',
        'destaque_novidade': False,
        'recem_lancado': True,
        'nota_media': Decimal('4.9'),
        'total_avaliacoes': 18,
        'imagem_static': 'img/produtos/miniatura-rpg-custom.jpg',
        'dimensoes': '8x8x10cm cada unidade (Kit com 10 peças)',
        'peso_estimado': '950g (kit completo)',
        'prazo_producao': '6 a 9 dias úteis',
        'descricao_curta': 'Lote sob medida com 10 totens, medalhões ou mini troféus 3D idênticos para premiar times, devs e amigos.',
        'descricao': (
            'Excelente para hackathons, brindes de times de tecnologia, lembranças para membros do seu clã/guilda '
            'ou mesas de RPG. Produzimos em série nas nossas Bambu Lab garantindo padronização dimensional impecável.'
        ),
        'destaques_lista': (
            'Valor referente ao pacote completo com 10 unidades personalizadas.\n'
            'Impressão multicolorida ou acabamento metálico ouro/prata/bronze.\n'
            'Padronização de alta precisão em todas as 10 peças.\n'
            'Atendimento ágil para prazos de eventos.'
        ),
        'galeria': [
            ('img/produtos/miniatura-rpg-custom.jpg', 'Detalhe de miniaturas em escala'),
            ('img/produtos/trofeu-esports-3d.jpg', 'Acabamento metálico para premiações'),
        ],
        'avaliacoes': [
            ('TechLead Marcos', 5, 'Demos para os 10 devs da squad no lançamento do sistema e virou febre nas mesas do escritório!', 'Há 3 semanas'),
        ],
    },

    # --- ITENS DECORATIVOS PARA GABINETE DE COMPUTADORES (#39 a #41) ---
    {
        'nome': 'Núcleo Reator Sci-Fi Iluminado Decorativo para Interior de Gabinete PC',
        'slug': 'nucleo-reator-sci-fi-decorativo-interno-gabinete',
        'sku': 'AND-DEC-039',
        'categoria_slug': 'decor-gabinete',
        'franquia': 'Sci-Fi Hardware Mod',
        'tema_vitrine': 'gabinetes',
        'subtema': 'filme',
        'tipo_peca': 'suportes',
        'preco': Decimal('149.90'),
        'desconto_percentual': 15,
        'badge': 'MOD SCI-FI',
        'destaque_novidade': True,
        'recem_lancado': True,
        'nota_media': Decimal('5.0'),
        'total_avaliacoes': 33,
        'imagem_static': 'img/produtos/decor-reator-gabinete.jpg',
        'material': 'PETG Térmico + Cristal Translúcido Ciano/Violeta',
        'dimensoes': '11x6x12,5cm (Base magnética p/ gabinete)',
        'peso_estimado': '175g',
        'prazo_producao': '3 a 5 dias úteis',
        'descricao_curta': 'Turbina de energia sci-fi com núcleo translúcido e base magnética para decorar o interior do seu PC gamer.',
        'descricao': (
            'Transforme o interior do seu gabinete aquário em uma verdadeira nave ou laboratório futurista! '
            'Construído em PETG resistente ao calor, o Núcleo Reator possui anel mecânico pintado em gunmetal, '
            'prata escovada e roxo metálico envolvendo um cristal facetado translúcido.\n\n'
            'Pode ser fixado no PSU shroud por ímã ou parafusado em qualquer slot livre de fan 120mm!'
        ),
        'destaques_lista': (
            'Dupla fixação: base magnética para apoiar ou furação traseira compatível com slot 120mm.\n'
            'Fabricado 100% em PETG: suporta o calor contínuo do interior do gabinete.\n'
            'Núcleo cristalino que capta e multiplica a luz ARGB do PC (ou LED próprio na opção Premium).\n'
            'Visual mecânico exclusivo inspirado em reatores de ficção científica.'
        ),
        'galeria': [
            ('img/produtos/decor-reator-gabinete.jpg', 'Núcleo Reator Sci-Fi para interior de gabinete'),
            ('img/produtos/decor-gabinete-grills.jpg', 'Combinação com Fan Grills 120mm'),
        ],
        'avaliacoes': [
            ('Lucas Hardware', 5, 'Coloquei no espaço vazio ao lado da placa-mãe no gabinete aquário e parece uma peça da ASUS ROG!', 'Há 3 dias'),
        ],
    },
    {
        'nome': 'Portal Rúnico & Moldura Decorativa Interna para Slot 120mm de Gabinete',
        'slug': 'portal-runico-moldura-decorativa-slot-120mm-gabinete',
        'sku': 'AND-DEC-040',
        'categoria_slug': 'decor-gabinete',
        'franquia': 'Fantasia & PC Modding',
        'tema_vitrine': 'gabinetes',
        'subtema': 'jogo',
        'tipo_peca': 'suportes',
        'preco': Decimal('129.90'),
        'desconto_percentual': 15,
        'badge': 'PC AQUÁRIO',
        'destaque_novidade': False,
        'recem_lancado': True,
        'nota_media': Decimal('4.9'),
        'total_avaliacoes': 21,
        'imagem_static': 'img/produtos/decor-gabinete-grills.jpg',
        'material': 'PETG Resistente ao Calor + Acrílico Espelhado',
        'dimensoes': '120x120x18mm',
        'peso_estimado': '150g',
        'prazo_producao': '3 a 5 dias úteis',
        'descricao_curta': 'Moldura tridimensional com runas translúcidas para transformar o fan traseiro ou lateral em um portal.',
        'descricao': (
            'Projetado para encaixar diretamente sobre o fan traseiro de exaustão ou lateral de 120mm sem bloquear '
            'a passagem central de ar, criando um aro rúnico iluminado pelo próprio LED da sua ventoinha.'
        ),
        'destaques_lista': (
            'Aproveita o próprio LED ARGB da ventoinha já instalada no seu PC.\n'
            'Centro 100% livre para manter máxima eficiência térmica de exaustão.\n'
            'PETG de engenharia que não resseca nem deforma.\n'
            'Instalação rápida nos 4 parafusos originais do fan.'
        ),
        'galeria': [
            ('img/produtos/decor-gabinete-grills.jpg', 'Acessórios decorativos 120mm para gabinete'),
            ('img/produtos/decor-reator-gabinete.jpg', 'Mods internos iluminados Andrômeda'),
        ],
        'avaliacoes': [
            ('Bruno Setup', 5, 'Deu vida pro fan traseiro que sempre ficava sem graça! Encaixou de primeira.', 'Há 1 semana'),
        ],
    },
    {
        'nome': 'Kit Armadura Mecha Decorativa para Tubos de WaterCooler & Cabos GPU',
        'slug': 'kit-armadura-mecha-tubos-watercooler-cabos-gabinete',
        'sku': 'AND-DEC-041',
        'categoria_slug': 'decor-gabinete',
        'franquia': 'Mecha Cable Mod',
        'tema_vitrine': 'gabinetes',
        'subtema': 'anime',
        'tipo_peca': 'suportes',
        'preco': Decimal('89.90'),
        'desconto_percentual': 18,
        'badge': 'CABLE MOD',
        'destaque_novidade': False,
        'recem_lancado': True,
        'nota_media': Decimal('4.8'),
        'total_avaliacoes': 29,
        'imagem_static': 'img/produtos/kit-gabinete-gpu.jpg',
        'material': 'PETG Flex-Clip Antirrisco',
        'dimensoes': '6 Clipes Articulados (Mangueiras 10–13mm) + Organizador 24-pin',
        'peso_estimado': '110g',
        'prazo_producao': '2 a 4 dias úteis',
        'descricao_curta': 'Clipes estilo exoesqueleto mecha que alinham as mangueiras do WaterCooler AIO e deixam o gabinete impecável.',
        'descricao': (
            'Chega de mangueiras de WaterCooler tortas ou encostando no vidro! Este kit de anéis articulados estilo '
            'armadura mecha abraça suavemente os tubos revestidos em nylon do seu AIO (Corsair, NZXT, Rise Mode, Lian Li, '
            'Cooler Master), mantendo-os paralelos e com estética futurista.'
        ),
        'destaques_lista': (
            'Encaixe snap-fit suave que não aperta nem danifica a malha das mangueiras.\n'
            'Mantém os dois tubos do WaterCooler alinhados com visual robótico limpo.\n'
            'Inclui pente decorativo combinando para o cabo 24 pinos da placa-mãe.\n'
            'Upgrade barato e de altíssimo impacto visual para qualquer PC.'
        ),
        'galeria': [
            ('img/produtos/kit-gabinete-gpu.jpg', 'Estética Mecha em preto fosco e roxo metálico'),
        ],
        'avaliacoes': [
            ('Rodrigo AIO', 5, 'Deixou as mangueiras do meu WaterCooler 360mm alinhadinhas como se fosse tubulação rígida custom!', 'Há 5 dias'),
        ],
    },

    # --- SUPORTES DE PLACA DE VÍDEO (#42 a #44) ---
    {
        'nome': 'Suporte de Placa de Vídeo (GPU) Obelisco Rúnico Nórdico 3D',
        'slug': 'suporte-placa-de-video-gpu-obelisco-runico-nordico',
        'sku': 'AND-GPU-042',
        'categoria_slug': 'suportes',
        'franquia': 'Mitologia Nórdica & Hardware',
        'tema_vitrine': 'gabinetes',
        'subtema': 'god',
        'tipo_peca': 'suportes',
        'preco': Decimal('129.90'),
        'desconto_percentual': 15,
        'badge': 'RÚNICO RGB',
        'destaque_novidade': False,
        'recem_lancado': True,
        'nota_media': Decimal('5.0'),
        'total_avaliacoes': 32,
        'imagem_static': 'img/produtos/suporte-gpu-runico.jpg',
        'material': 'PETG Textura Ardósia + Núcleo Translúcido Rúnico',
        'tinta_usada': 'Pedra Nórdica Escura + Filetes Ouro Velho + Runas Ciano',
        'dimensoes': 'Altura regulável de 7cm a 14cm (Rosca oculta)',
        'peso_estimado': '215g',
        'prazo_producao': '3 a 5 dias úteis',
        'descricao_curta': 'Pilar nórdico com runas entalhadas translúcidas e ajuste de altura por rosca para sustentar GPUs pesadas.',
        'descricao': (
            'O par perfeito para setups inspirados em God of War, Skyrim, Assassin’s Creed Valhalla e mitologia nórdica! '
            'O corpo do obelisco reproduz pedra esculpida com entalhes dourados e runas vazadas preenchidas por '
            'polímero translúcido que capta a iluminação do gabinete.\n\n'
            'O fuso superior roscado permite nivelar qualquer placa de vídeo dual ou triple-fan com precisão milimétrica.'
        ),
        'destaques_lista': (
            'Runas entalhadas que brilham com a luz ARGB interna do gabinete.\n'
            'Fuso roscado resistente com sapata de borracha macia no topo.\n'
            'Base circular com ímã de neodímio e anel antiderrapante.\n'
            'Impresso em PETG térmico para máxima durabilidade.'
        ),
        'galeria': [
            ('img/produtos/suporte-gpu-runico.jpg', 'Suporte de Placa de Vídeo Obelisco Rúnico Nórdico'),
            ('img/produtos/kratos-gow.jpg', 'Combinação temática com a estátua Kratos'),
        ],
        'avaliacoes': [
            ('Henrique GOW', 5, 'Coloquei embaixo da minha RTX 4070 Super num setup todo temático nórdico e casou 100%!', 'Há 4 dias'),
        ],
    },
    {
        'nome': 'Suporte de Placa de Vídeo (GPU) Sabre de Energia Sci-Fi Difusor',
        'slug': 'suporte-placa-de-video-gpu-sabre-energia-sci-fi',
        'sku': 'AND-GPU-043',
        'categoria_slug': 'suportes',
        'franquia': 'Sci-Fi Galáctico',
        'tema_vitrine': 'gabinetes',
        'subtema': 'filme',
        'tipo_peca': 'suportes',
        'preco': Decimal('139.90'),
        'desconto_percentual': 16,
        'badge': 'SCI-FI',
        'destaque_novidade': False,
        'recem_lancado': True,
        'nota_media': Decimal('4.9'),
        'total_avaliacoes': 27,
        'imagem_static': 'img/produtos/suporte-gpu-dragao.jpg',
        'material': 'PETG Prata/Preto + Haste Translúcida Difusora',
        'dimensoes': 'Diâmetro 4cm • Altura ajustável 7,5cm a 14,5cm',
        'peso_estimado': '165g',
        'prazo_producao': '3 a 5 dias úteis',
        'descricao_curta': 'Empunhadura cibernética com coluna luminosa translúcida que sustenta sua placa de vídeo com estilo espacial.',
        'descricao': (
            'Inspirado nas icônicas armas de energia das óperas espaciais, este suporte combina uma base esculpida '
            'como empunhadura metálica detalhada com haste central translúcida de alta rigidez estrutural.'
        ),
        'destaques_lista': (
            'Coluna central translúcida reforçada que difunde a luz dos fans inferiores.\n'
            'Ajuste telescópico de 75 mm a 145 mm.\n'
            'Base magnética segura que não desliza com a vibração dos coolers.\n'
            'Acabamento prata escovado e preto carbono.'
        ),
        'galeria': [
            ('img/produtos/suporte-gpu-dragao.jpg', 'Difusão de luz em suportes translúcidos'),
            ('img/produtos/decor-reator-gabinete.jpg', 'Linha Sci-Fi para interior de PC'),
        ],
        'avaliacoes': [
            ('Tiago Skywalker', 5, 'Simplesmente genial! Com o LED roxo do gabinete ligado parece um sabre sustentando a placa.', 'Há 1 semana'),
        ],
    },
    {
        'nome': 'Suporte de Placa de Vídeo (GPU) Braço Hidráulico Robótico Duplo',
        'slug': 'suporte-placa-de-video-gpu-braco-hidraulico-robotico',
        'sku': 'AND-GPU-044',
        'categoria_slug': 'suportes',
        'franquia': 'Engenharia & Mecha',
        'tema_vitrine': 'gabinetes',
        'subtema': 'jogo',
        'tipo_peca': 'suportes',
        'preco': Decimal('134.90'),
        'desconto_percentual': 15,
        'badge': 'HEAVY DUTY',
        'destaque_novidade': False,
        'recem_lancado': True,
        'nota_media': Decimal('4.9'),
        'total_avaliacoes': 35,
        'imagem_static': 'img/produtos/suporte-gpu-atlas.jpg',
        'material': 'PETG Reforçado 60% Infill Gyroid',
        'dimensoes': 'Altura regulável de 5,5cm a 15cm',
        'peso_estimado': '230g',
        'prazo_producao': '3 a 5 dias úteis',
        'descricao_curta': 'Projetado especialmente para GPUs ultra-pesadas (RTX 4080/4090/5080) com ampla faixa de ajuste desde 5,5 cm.',
        'descricao': (
            'Tem uma placa de vídeo de 3,5 ou 4 slots que deixa pouco espaço livre até o fundo do gabinete? '
            'Este modelo parte de apenas 5,5 cm de altura mínima e alcança até 15 cm com travamento duplo sem folgas.'
        ),
        'destaques_lista': (
            'Altura mínima reduzida (5,5 cm): ideal para placas gigantes de 3,5 e 4 slots.\n'
            'Preenchimento interno estrutural de 60% que suporta mais de 15 kg de compressão.\n'
            'Apoio largo emborrachado que distribui a pressão na carcaça da GPU.\n'
            'Zero interferência com as pás das ventoinhas.'
        ),
        'galeria': [
            ('img/produtos/suporte-gpu-atlas.jpg', 'Engenharia roscada de precisão para GPUs pesadas'),
            ('img/produtos/kit-gabinete-gpu.jpg', 'Acabamento industrial para gabinetes modernos'),
        ],
        'avaliacoes': [
            ('André 4090', 5, 'Minha Strix 4090 quase não deixava espaço embaixo e esse entrou perfeitamente com 6cm, travou 100% reta!', 'Há 6 dias'),
        ],
    },

    # --- MAQUETES (#45 a #47) ---
    {
        'nome': 'Maquete Arquitetônica 3D Santuário Japonês, Portão Torii & Sakura',
        'slug': 'maquete-arquitetonica-3d-santuario-japones-torii-sakura',
        'sku': 'AND-MAQ-045',
        'categoria_slug': 'dioramas',
        'franquia': 'Arquitetura Oriental & Games',
        'tema_vitrine': 'personalizados',
        'subtema': 'anime',
        'tipo_peca': 'maquetes',
        'preco': Decimal('399.00'),
        'desconto_percentual': 15,
        'badge': 'OBRA DE ARTE',
        'destaque_novidade': True,
        'recem_lancado': True,
        'nota_media': Decimal('5.0'),
        'total_avaliacoes': 42,
        'imagem_static': 'img/produtos/maquete-torii-japones.jpg',
        'tipo_impressao': 'FDM Micro-Camada 0.10mm + Flocagem Botânica',
        'dimensoes': '24x24x23cm',
        'peso_estimado': '1,05kg',
        'prazo_producao': '6 a 9 dias úteis',
        'descricao_curta': 'Pagode tradicional no topo do rochedo com escadaria de pedra, lanternas, Torii vermelho e cerejeira florida.',
        'descricao': (
            'Uma peça contemplativa de beleza extraordinária para estantes, salas e escritórios! Inspirada nos santuários '
            'de Kyoto e em jogos como Ghost of Tsushima e Sekiro, esta maquete reúne carpintaria tradicional em miniatura, '
            'telhados curvos detalhados, lanternas de pedra ao longo da escadaria e uma cerejeira Sakura montada '
            'artesanalmente flor por flor.\n\n'
            'Exibida sobre base circular preta fosca que destaca as cores naturais das rochas e das flores rosadas.'
        ),
        'destaques_lista': (
            'Cerejeira Sakura modelada à mão com folhagem cenográfica rosa delicada.\n'
            'Portão Torii em vermelho laca tradicional e telhado de pagode riqueza milimétrica.\n'
            'Rochas pintadas com 4 camadas de dry-brush mineral e musgo realista.\n'
            'Peça de decoração sofisticada que encanta gamers, arquitetos e amantes do Japão.'
        ),
        'galeria': [
            ('img/produtos/maquete-torii-japones.jpg', 'Maquete Santuário Japonês com Portão Torii e Sakura'),
            ('img/produtos/maquete-castelo-3d.jpg', 'Linha de Maquetes Arquitetônicas Andrômeda'),
        ],
        'avaliacoes': [
            ('Arq. Juliana K.', 5, 'Deixei na mesa de reunião do meu escritório de arquitetura e absolutamente todo cliente fica encantado!', 'Há 2 dias'),
            ('Kenji M.', 5, 'A cerejeira e as pequenas lanternas na escada de pedra têm um capricho fora do comum.', 'Há 1 semana'),
        ],
    },
    {
        'nome': 'Maquete 3D Hangar Espacial Sci-Fi & Doca de Manutenção com LED',
        'slug': 'maquete-3d-hangar-espacial-sci-fi-doca-led',
        'sku': 'AND-MAQ-046',
        'categoria_slug': 'dioramas',
        'franquia': 'Exploração Espacial Sci-Fi',
        'tema_vitrine': 'personalizados',
        'subtema': 'filme',
        'tipo_peca': 'maquetes',
        'preco': Decimal('429.00'),
        'desconto_percentual': 15,
        'badge': 'HANGAR 3D',
        'destaque_novidade': False,
        'recem_lancado': True,
        'nota_media': Decimal('4.9'),
        'total_avaliacoes': 19,
        'imagem_static': 'img/banner-andromeda-3.jpg',
        'dimensoes': '28x24x18cm',
        'peso_estimado': '1,15kg',
        'prazo_producao': '7 a 9 dias úteis',
        'descricao_curta': 'Base de comando espacial modular com passarelas técnicas, naves em escala e pontos luminosos violeta/ciano.',
        'descricao': (
            'Para fãs de Starfield, Star Wars, Mass Effect e ficção científica: esta maquete modular recria uma doca '
            'orbital repleta de tubulações industriais, torres de radar, mechas em miniatura e pista de pouso.'
        ),
        'destaques_lista': (
            'Riqueza de detalhes mecânicos sci-fi (greebles, passarelas e veículos em escala).\n'
            'Pintura com técnica de desgaste metálico espacial e sinalizações de pista.\n'
            'Compatível com iluminação LED ciano/roxa embutida sob as plataformas.\n'
            'Excelente peça central para mesas largas e estantes temáticas.'
        ),
        'galeria': [
            ('img/banner-andromeda-3.jpg', 'Diorama Sci-Fi iluminado na bancada do estúdio'),
            ('img/produtos/maquete-dust2-cs.jpg', 'Nível de detalhamento das maquetes táticas'),
        ],
        'avaliacoes': [
            ('Comandante Leo', 5, 'Os mini mechas e a nave pousada na plataforma com os pontinhos de luz dão uma escala épica!', 'Há 2 semanas'),
        ],
    },
    {
        'nome': 'Maquete Histórica Anfiteatro Clássico & Colunas em Corte 3D',
        'slug': 'maquete-historica-anfiteatro-classico-corte-3d',
        'sku': 'AND-MAQ-047',
        'categoria_slug': 'dioramas',
        'franquia': 'História & Arquitetura Clássica',
        'tema_vitrine': 'filmes',
        'subtema': 'filme',
        'tipo_peca': 'maquetes',
        'preco': Decimal('349.00'),
        'desconto_percentual': 12,
        'badge': 'CLÁSSICO',
        'destaque_novidade': False,
        'recem_lancado': True,
        'nota_media': Decimal('4.9'),
        'total_avaliacoes': 15,
        'imagem_static': 'img/personalizados-ex1.webp',
        'tinta_usada': 'Travertino Romano Acrílico + Sépia Envelhecido',
        'dimensoes': '26x22x14cm',
        'peso_estimado': '890g',
        'prazo_producao': '5 a 8 dias úteis',
        'descricao_curta': 'Reprodução fiel em escala das arcadas, arquibancadas e câmaras subterrâneas da arquitetura clássica.',
        'descricao': (
            'Peça cultural e decorativa impressa com alta resolução geométrica, revelando tanto a fachada monumental '
            'de arcos sobrepostos quanto o hipogeu interno da arena. Pintada à mão em tons autênticos de pedra travertino.'
        ),
        'destaques_lista': (
            'Dezenas de arcadas vazadas impressas com precisão dimensional.\n'
            'Pintura mineral fosca com lavagem sépia que destaca cada degrau.\n'
            'Ideal para escritórios, estantes de livros, professores e entusiastas de história.\n'
            'Base rígida com feltro protetor inferior para não riscar móveis.'
        ),
        'galeria': [
            ('img/personalizados-ex1.webp', 'Maquete arquitetônica clássica em escala'),
            ('img/produtos/maquete-castelo-3d.jpg', 'Acabamento de pedraria histórica'),
        ],
        'avaliacoes': [
            ('Dr. Ricardo A.', 5, 'Fica entre meus livros de História Antiga e todos acham que trouxe de museu na Itália.', 'Há 1 mês'),
        ],
    },

    # --- MÁSCARAS E COSPLAY (#48 a #49) ---
    {
        'nome': 'Capacete Cosplay Caçador Galáctico Prata Beskar — Escala 1:1 com Visor',
        'slug': 'capacete-cosplay-cacador-galactico-prata-beskar-1-1',
        'sku': 'AND-COS-048',
        'categoria_slug': 'mascaras',
        'franquia': 'Sci-Fi Galáctico',
        'tema_vitrine': 'filmes',
        'subtema': 'serie',
        'tipo_peca': 'mascaras',
        'preco': Decimal('479.00'),
        'desconto_percentual': 16,
        'badge': 'BESKAR 1:1',
        'destaque_novidade': True,
        'recem_lancado': True,
        'nota_media': Decimal('5.0'),
        'total_avaliacoes': 48,
        'imagem_static': 'img/produtos/capacete-beskar-cosplay.jpg',
        'material': 'PLA+ Alto Impacto + Visor Acrílico Fumê + Forro EVA',
        'tinta_usada': 'Cromo Metálico Beskar + Verniz Automotivo PU',
        'dimensoes': '24x27x29cm (Vestível Adulto até 62cm)',
        'peso_estimado': '820g',
        'prazo_producao': '6 a 9 dias úteis',
        'descricao_curta': 'Capacete espacial completo em tamanho real com acabamento metálico espelhado escovado, visor T fumê e pedestal.',
        'descricao': (
            'Este é o caminho! Produzido em escala real 1:1 e finalizado através de 6 etapas de lixamento úmido, '
            'base preta brilhante e metalização prata Beskar selada com verniz automotivo resistente ao toque.\n\n'
            'Equipado com lente acrílica fumê curvada no visor em T (você enxerga perfeitamente de dentro para fora, '
            'enquanto quem olha de fora vê apenas o visor escuro misterioso!) e estofamento interno removível.'
        ),
        'destaques_lista': (
            'Pintura metalizada padrão cinema com reflexo real de liga metálica.\n'
            'Visor em T em policarbonato fumê com ótima visibilidade e privacidade total.\n'
            'Espumas internas confortáveis ajustáveis por velcro.\n'
            'Acompanha pedestal expositor preto fosco de bancada.'
        ),
        'galeria': [
            ('img/produtos/capacete-beskar-cosplay.jpg', 'Capacete Caçador Galáctico Prata Beskar no pedestal'),
            ('img/produtos/mascara-mercenaria.jpg', 'Acabamento 1:1 da divisão Cosplay Andrômeda'),
        ],
        'avaliacoes': [
            ('Pedro Din', 5, 'O brilho metálico desse capacete pessoalmente é inacreditável! Ninguém acredita que foi impresso em 3D.', 'Há 2 dias'),
            ('Carla S.', 5, 'Confortável por dentro, o visor escuro esconde totalmente o rosto nas fotos e ainda vem com o suporte!', 'Há 2 semanas'),
        ],
    },
    {
        'nome': 'Máscara Cosplay Kitsune Cyber-Mística Escala 1:1 Pintada à Mão',
        'slug': 'mascara-cosplay-kitsune-cyber-mistica-1-1',
        'sku': 'AND-COS-049',
        'categoria_slug': 'mascaras',
        'franquia': 'Fortnite & Cultura Pop Japonesa',
        'tema_vitrine': 'games',
        'subtema': 'fortnite',
        'tipo_peca': 'mascaras',
        'preco': Decimal('289.00'),
        'desconto_percentual': 15,
        'badge': 'COSPLAY',
        'destaque_novidade': False,
        'recem_lancado': True,
        'nota_media': Decimal('4.9'),
        'total_avaliacoes': 26,
        'imagem_static': 'img/produtos/mascara-oni-cyberpunk.jpg',
        'material': 'PLA+ Leve + Elástico Acetinado + Apoios em EVA',
        'dimensoes': '20x17x26cm (Escala 1:1 Vestível)',
        'peso_estimado': '360g',
        'prazo_producao': '4 a 6 dias úteis',
        'descricao_curta': 'Máscara de raposa Kitsune com orelhas esculpidas e pintura em branco perolado, magenta, preto e ouro.',
        'descricao': (
            'Inspirada nas skins Kitsune favoritas dos jogos Battle Royale e festivais japoneses, esta máscara facial '
            'completa é superleve (360g), conta com aberturas oculares discretas com tela escura e pintura de alto contraste.'
        ),
        'destaques_lista': (
            'Design ergonômico leve ideal para eventos de anime, lives e decoração de parede.\n'
            'Pintura com detalhes em ouro metálico e verniz protetor acetinado.\n'
            'Alças reguláveis confortáveis que não puxam o cabelo.\n'
            'Pode ser pendurada na parede ou exibida em suporte.'
        ),
        'galeria': [
            ('img/produtos/mascara-oni-cyberpunk.jpg', 'Acabamento de máscaras orientais vestíveis'),
            ('img/produtos/fortnite-drift.jpg', 'Inspiração visual Kitsune nos games'),
        ],
        'avaliacoes': [
            ('Mika Cos', 5, 'Usei no evento de anime o sábado todo e depois pendurei na parede do quarto. Linda demais!', 'Há 1 semana'),
        ],
    },

    # --- ACTION FIGURES (#50 a #52) ---
    {
        'nome': 'Caçador de Monstros Lobo Branco — Action Figure 3D com Espadas Gêmeas',
        'slug': 'cacador-de-monstros-lobo-branco-action-figure-3d',
        'sku': 'AND-FIG-050',
        'categoria_slug': 'figures',
        'franquia': 'RPG Fantasia Sombria',
        'tema_vitrine': 'games',
        'subtema': 'god',
        'tipo_peca': 'figures',
        'preco': Decimal('519.00'),
        'desconto_percentual': 16,
        'badge': 'ÉPICO',
        'destaque_novidade': True,
        'recem_lancado': True,
        'nota_media': Decimal('5.0'),
        'total_avaliacoes': 44,
        'imagem_static': 'img/produtos/figure-lobo-bruxo.jpg',
        'tinta_usada': 'Acrílica Couro Envelhecido + Prata Metálica + Verniz Fosco',
        'dimensoes': '24x23x49cm',
        'peso_estimado': '1,25kg',
        'prazo_producao': '6 a 8 dias úteis',
        'descricao_curta': 'Estátua colecionável do lendário bruxo espadachim sacando a espada de prata em base de ruínas florestais.',
        'descricao': (
            'Uma obra-prima para fãs de The Witcher e RPGs medievais! A escultura retrata o guerreiro de cabelos brancos '
            'em armadura de couro cravejado e cota de malha, medalhão de lobo no peito, sacando sua espada longa de prata '
            'enquanto a espada de aço permanece embainhada nas costas.\n\n'
            'A base circular reproduz ruínas antigas cobertas por pedras e vegetação rasteira.'
        ),
        'destaques_lista': (
            'Textura impressionante de cota de malha, couro costurado e cicatrizes faciais.\n'
            'Duas espadas detalhadas (prata em punho + aço na bainha dorsal).\n'
            'Medalhão esculpido em relevo com pintura prata envelhecida.\n'
            'Disponível até a escala monumental 1/4 (65 cm).'
        ),
        'galeria': [
            ('img/produtos/figure-lobo-bruxo.jpg', 'Action Figure Caçador de Monstros Lobo Branco'),
            ('img/produtos/kratos-gow.jpg', 'Linha Guerreiros Lendários dos Games'),
        ],
        'avaliacoes': [
            ('Rafael de Rívia', 5, 'A textura da cota de malha nos ombros e o brilho da espada de prata ficaram dignos de edição de colecionador oficial!', 'Há 3 dias'),
            ('Priscila B.', 5, 'Riqueza de detalhes impressionante no rosto e na base de pedras.', 'Há 2 semanas'),
        ],
    },
    {
        'nome': 'Ronin Cyberpunk — Action Figure 3D com Katana Térmica & Base Urbana',
        'slug': 'ronin-cyberpunk-action-figure-3d-katana-termica',
        'sku': 'AND-FIG-051',
        'categoria_slug': 'figures',
        'franquia': 'Cyberpunk Sci-Fi',
        'tema_vitrine': 'games',
        'subtema': 'cod',
        'tipo_peca': 'figures',
        'preco': Decimal('489.00'),
        'desconto_percentual': 15,
        'badge': 'CYBERPUNK',
        'destaque_novidade': False,
        'recem_lancado': True,
        'nota_media': Decimal('4.9'),
        'total_avaliacoes': 31,
        'imagem_static': 'img/produtos/figure-ronin-cyberpunk.jpg',
        'tinta_usada': 'Pintura Multicamadas + Efeito Brilho Térmico OSL na Lâmina',
        'dimensoes': '23x22x48cm',
        'peso_estimado': '1,15kg',
        'prazo_producao': '5 a 7 dias úteis',
        'descricao_curta': 'Mercenário samurai futurista com jaqueta techwear, visor cibernético e katana aquecida em violeta e ouro.',
        'descricao': (
            'Direto das metrópoles distópicas iluminadas por néon para o seu setup! Esta action figure se destaca pela '
            'técnica artística de pintura OSL (Object Source Lighting), onde o brilho incandescente da katana térmica '
            'e do visor reflete de forma realista nas dobras da jaqueta escura e no asfalto molhado da base.'
        ),
        'destaques_lista': (
            'Pintura artística com técnica OSL simulando reflexo néon real na roupa.\n'
            'Jaqueta techwear rica em cabos, implantes cibernéticos e texturas foscas.\n'
            'Base urbana simulando asfalto úmido de metrópole futurista.\n'
            'Combina perfeitamente com setups RGB em tons de roxo, ciano e dourado.'
        ),
        'galeria': [
            ('img/produtos/figure-ronin-cyberpunk.jpg', 'Action Figure Ronin Cyberpunk com Katana Térmica'),
            ('img/produtos/quadro-katana-led.jpg', 'Coleção Cyberpunk Samurai Andrômeda'),
        ],
        'avaliacoes': [
            ('V_NightCity', 5, 'A pintura da lâmina parece que está realmente acesa mesmo sem LED! Trabalho de artista de mão cheia.', 'Há 5 dias'),
        ],
    },
    {
        'nome': 'Paladino Espada Rúnica — Action Figure 3D Edição Fantasia Arcana',
        'slug': 'paladino-espada-runica-action-figure-3d-arcana',
        'sku': 'AND-FIG-052',
        'categoria_slug': 'figures',
        'franquia': 'Fantasia Épica & RPG',
        'tema_vitrine': 'games',
        'subtema': 'lol',
        'tipo_peca': 'figures',
        'preco': Decimal('459.00'),
        'desconto_percentual': 15,
        'badge': 'COLEÇÃO RPG',
        'destaque_novidade': False,
        'recem_lancado': True,
        'nota_media': Decimal('4.9'),
        'total_avaliacoes': 23,
        'imagem_static': 'img/produtos/miniatura-rpg-custom.jpg',
        'dimensoes': '24x22x45cm',
        'peso_estimado': '1,18kg',
        'prazo_producao': '6 a 8 dias úteis',
        'descricao_curta': 'Guerreiro arcano em armadura completa empunhando espada rúnica violeta sobre pedestal de masmorra.',
        'descricao': (
            'Versão em grande escala de colecionador (45 cm na escala padrão 1/6) do nosso campeão arcano! '
            'Armadura completa pintada em aço brunido com filigranas douradas, manto esvoaçante com sombreamento '
            'em degradê e lâmina mágica em violeta vibrante.'
        ),
        'destaques_lista': (
            'Armadura rica em filigranas douradas pintadas com pincel 000 de precisão.\n'
            'Lâmina rúnica com transição em degradê do violeta profundo ao lilás luminoso.\n'
            'Base circular de lajes de pedra esculpidas.\n'
            'Peça imponente para amantes de Elden Ring, Baldur’s Gate 3 e World of Warcraft.'
        ),
        'galeria': [
            ('img/produtos/miniatura-rpg-custom.jpg', 'Estátua Paladino Espada Rúnica'),
            ('img/produtos/maquete-castelo-3d.jpg', 'Ambientação Fantasia Medieval'),
        ],
        'avaliacoes': [
            ('Arthur D.', 5, 'Peguei na escala 1/6 de 45cm e os detalhes dourados da armadura são de cair o queixo!', 'Há 1 semana'),
        ],
    },
]


class Command(BaseCommand):
    help = 'Popula o banco de dados da Andrômeda Studio com categorias, 12 produtos, galerias e avaliações.'

    def handle(self, *args, **options):
        categorias_map = {}
        for cat_data in CATEGORIAS_SEED:
            cat, _ = Categoria.objects.update_or_create(
                slug=cat_data['slug'],
                defaults=cat_data,
            )
            categorias_map[cat.slug] = cat

        for prod_data in PRODUTOS_SEED:
            dados = prod_data.copy()
            cat_slug = dados.pop('categoria_slug')
            galeria = dados.pop('galeria', [])
            avaliacoes = dados.pop('avaliacoes', [])
            dados['categoria'] = categorias_map[cat_slug]

            produto, criado = Produto.objects.update_or_create(
                slug=dados['slug'],
                defaults=dados,
            )

            # Atualiza galeria padrão se ainda não houver imagens
            produto.imagens.all().delete()
            for idx, (caminho, legenda) in enumerate(galeria):
                ProdutoImagem.objects.create(
                    produto=produto,
                    imagem_static=caminho,
                    legenda=legenda,
                    ordem=idx,
                )

            if criado or not produto.avaliacoes.exists():
                for autor, nota, comentario, tempo in avaliacoes:
                    AvaliacaoProduto.objects.create(
                        produto=produto,
                        autor=autor,
                        nota=nota,
                        comentario=comentario,
                        data_exibicao=tempo,
                        verificada=True,
                    )

        pedidos_exemplo = [
                {
                    'codigo': 'AND-9F4A21',
                    'nome_cliente': 'Lucas Martins',
                    'email': 'lucas.martins@email.com',
                    'telefone': '(11) 99812-4410',
                    'cep': '01310-100',
                    'endereco': 'Av. Paulista, 1578 - Bela Vista',
                    'cidade_uf': 'São Paulo / SP',
                    'forma_pagamento': 'pix',
                    'status': 'producao',
                    'observacoes': 'Caprichar no efeito néon roxo da base de Zaun!',
                    'itens': [
                        ('jinx-league-of-legends-escultura-3d', 'Escala 1/6 (50 cm)', 'Pintura Feita à Mão', 1),
                    ],
                },
                {
                    'codigo': 'AND-7C8B14',
                    'nome_cliente': 'Henrique Vasconcelos',
                    'email': 'henrique.v@email.com',
                    'telefone': '(21) 99744-8821',
                    'cep': '22041-001',
                    'endereco': 'Av. Atlântica, 2100 - Copacabana',
                    'cidade_uf': 'Rio de Janeiro / RJ',
                    'forma_pagamento': 'cartao',
                    'status': 'recebido',
                    'observacoes': '',
                    'itens': [
                        ('kratos-god-of-war-machado-leviathan', 'Escala 1/6 (52 cm)', 'Pintura Premium + Base LED', 1),
                        ('kit-gabinete-suporte-gpu-fan-grills-3d', 'Padrão 120mm', 'Pintura à Mão', 1),
                    ],
                },
                {
                    'codigo': 'AND-3E5D90',
                    'nome_cliente': 'Beatriz Cavalcanti',
                    'email': 'bia.cav@email.com',
                    'telefone': '(31) 99123-7740',
                    'cep': '30130-000',
                    'endereco': 'Praça Sete, 450 - Centro',
                    'cidade_uf': 'Belo Horizonte / MG',
                    'forma_pagamento': 'pix',
                    'status': 'enviado',
                    'observacoes': 'Cristais com LED azul ciano.',
                    'itens': [
                        ('hollow-knight-diorama-cristais-hallownest', 'Padrão (20x20x26cm)', 'Pintura Premium + Base LED', 1),
                    ],
                },
                {
                    'codigo': 'AND-6A2F08',
                    'nome_cliente': 'Thiago Barros',
                    'email': 'thiago.warzone@email.com',
                    'telefone': '(41) 98877-3312',
                    'cep': '80010-010',
                    'endereco': 'Rua XV de Novembro, 820',
                    'cidade_uf': 'Curitiba / PR',
                    'forma_pagamento': 'pix',
                    'status': 'concluido',
                    'observacoes': '',
                    'itens': [
                        ('ghost-call-of-duty-warzone-estatua-3d', 'Escala 1/6 (48 cm)', 'Pintura Feita à Mão', 1),
                        ('operador-tatico-cs2-figure-3d', 'Escala 1/8 (40 cm)', 'Pintura Feita à Mão', 1),
                    ],
                },
                {
                    'codigo': 'AND-1D9C55',
                    'nome_cliente': 'Matheus Duarte',
                    'email': 'matheus.cosplay@email.com',
                    'telefone': '(51) 99650-1190',
                    'cep': '90010-150',
                    'endereco': 'Av. Borges de Medeiros, 512',
                    'cidade_uf': 'Porto Alegre / RS',
                    'forma_pagamento': 'boleto',
                    'status': 'producao',
                    'observacoes': 'Circunferência da cabeça: 58 cm.',
                    'itens': [
                        ('mascara-cosplay-mercenario-marvel-1-1', 'Escala Real 1:1', 'Pintura Feita à Mão', 1),
                    ],
                },
            ]

        for ped_info in pedidos_exemplo:
            if Pedido.objects.filter(codigo=ped_info['codigo']).exists():
                continue
            itens_raw = ped_info.pop('itens')
            subtotal = Decimal('0.00')
            itens_objs = []
            for slug_p, esc, acab, qtd in itens_raw:
                prod_obj = Produto.objects.filter(slug=slug_p).first()
                if not prod_obj:
                    continue
                preco_u = prod_obj.preco
                subtotal += preco_u * qtd
                itens_objs.append((prod_obj, esc, acab, qtd, preco_u))

            desconto = (subtotal * Decimal('0.05')).quantize(Decimal('0.01')) if ped_info['forma_pagamento'] == 'pix' else Decimal('0.00')
            ped = Pedido.objects.create(
                subtotal=subtotal,
                desconto=desconto,
                frete=Decimal('0.00'),
                total=subtotal - desconto,
                **ped_info,
            )
            for prod_obj, esc, acab, qtd, preco_u in itens_objs:
                ItemPedido.objects.create(
                    pedido=ped,
                    produto=prod_obj,
                    nome_produto=prod_obj.nome,
                    escala=esc,
                    acabamento=acab,
                    quantidade=qtd,
                    preco_unitario=preco_u,
                )

        for email_vip in [
            'lucas.martins@email.com',
            'colecionador3d@gmail.com',
            'bia.cav@email.com',
            'setup.gamer.br@outlook.com',
        ]:
            NewsletterInscricao.objects.get_or_create(email=email_vip)

        self.stdout.write(
            self.style.SUCCESS(
                f'Loja populada com sucesso: {Categoria.objects.count()} categorias, {Produto.objects.count()} produtos e {Pedido.objects.count()} pedidos!'
            )
        )
