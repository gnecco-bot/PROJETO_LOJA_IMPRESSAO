// ==========================================================
// MENU LATERAL DE CATEGORIAS + BUSCA NA NAVBAR
// ==========================================================
const btnCategorias = document.getElementById('categorias');
const btnMenuMobile = document.getElementById('btn-menu-mobile');
const menu = document.getElementById('menu');

function abrirMenu() {
    if (menu) menu.style.display = 'block';
}

if (btnCategorias) {
    btnCategorias.addEventListener('click', abrirMenu);
}

if (btnMenuMobile) {
    btnMenuMobile.addEventListener('click', abrirMenu);
}

function fecharMenu() {
    if (menu) menu.style.display = 'none';
}

function buscarModelo(event) {
    event.preventDefault();
    const campo = document.getElementById('search');
    const termo = (campo?.value || '').trim().toLowerCase();
    if (!termo) return false;

    const rotasBusca = [
        { palavras: ['jinx', 'lol', 'league'], destino: '#section-games', acao: () => typeof gameClick === 'function' && gameClick('lol') },
        { palavras: ['cs', 'counter', 'romanov', 'terrorista'], destino: '#section-games', acao: () => typeof gameClick === 'function' && gameClick('cs') },
        { palavras: ['god', 'kratos', 'war'], destino: '#section-games', acao: () => typeof gameClick === 'function' && gameClick('god') },
        { palavras: ['hollow', 'knight'], destino: '#section-games', acao: () => typeof gameClick === 'function' && gameClick('hollow') },
        { palavras: ['tf', 'fortress', 'soldier', 'scout'], destino: '#section-games', acao: () => typeof gameClick === 'function' && gameClick('tf') },
        { palavras: ['valorant', 'jett', 'omen'], destino: '#section-games', acao: () => typeof gameClick === 'function' && gameClick('valorant') },
        { palavras: ['cod', 'duty', 'ghost'], destino: '#section-games', acao: () => typeof gameClick === 'function' && gameClick('cod') },
        { palavras: ['fortnite', 'peely'], destino: '#section-games', acao: () => typeof gameClick === 'function' && gameClick('fortnite') },
        { palavras: ['marvel', 'homem', 'iron', 'deadpool', 'comic'], destino: '#section-comics', acao: () => typeof comicClick === 'function' && comicClick('marvel') },
        { palavras: ['dc', 'batman', 'coringa', 'superman'], destino: '#section-comics', acao: () => typeof comicClick === 'function' && comicClick('dc') },
        { palavras: ['gabinete', 'pc', 'suporte', 'anime', 'serie'], destino: '#section-gabinetes', acao: null },
        { palavras: ['maquete', 'diorama', 'personalizado', 'encomenda'], destino: '#section-personalizados', acao: null },
        { palavras: ['rock', 'balboa', 'novidade'], destino: '#destaques', acao: null },
    ];

    const match = rotasBusca.find((r) => r.palavras.some((p) => termo.includes(p)));
    const alvo = document.querySelector(match ? match.destino : '#destaques');

    if (alvo) {
        if (match?.acao) match.acao();
        alvo.scrollIntoView({ behavior: 'smooth', block: 'start' });
    } else if (typeof urlProduto !== 'undefined') {
        window.location.href = urlProduto;
    } else {
        window.location.href = '/';
    }

    return false;
}

window.addEventListener('click', (event) => {
    if (menu && event.target === menu) {
        menu.style.display = 'none';
    }
});

document.addEventListener('keydown', (event) => {
    if (event.key === 'Escape' && menu && menu.style.display === 'block') {
        fecharMenu();
    }
});

// ==========================================================
// AUXILIARES DE VITRINE
// ==========================================================
function marcarAbaAtiva(navSelector, elementoClicado, classeAtiva = 'ativa') {
    const nav = document.querySelector(navSelector);
    if (!nav) return;
    nav.querySelectorAll('a').forEach((a) => a.classList.remove(classeAtiva));
    if (elementoClicado) {
        elementoClicado.classList.add(classeAtiva);
    }
}

function marcarSubtabAtiva(containerSelector, tipo) {
    const links = document.querySelectorAll(`${containerSelector} .itens nav a`);
    const mapa = { figures: 0, maquetes: 1, mascaras: 2 };
    const alvo = mapa[tipo] ?? 0;
    links.forEach((a, idx) => a.classList.toggle('subtab-ativa', idx === alvo));
}

function prepararSubtabsGames() {
    const links = document.querySelectorAll('#conteudo_game .itens nav a');
    links.forEach((a, idx) => {
        a.classList.toggle('subtab-ativa', idx === 0);
        a.addEventListener('click', (e) => e.preventDefault());
    });
}

// ==========================================================
// SEÇÃO GAMES 3D
// ==========================================================
const gamesExtras = {
    valorant: {
        cor: '#6e141f',
        titulo: 'VALORANT',
        banner: 'https://cdn2.steamgriddb.com/thumb/bf0ff26ebab44b083822745e7422ab00.jpg',
        itens: {
            figures: ['JETT', 'REYNA', 'OMEN', 'SAGE'],
            maquetes: ['MAPA BIND', 'MAPA ASCENT', 'SPIKE 3D', 'MAPA HAVEN'],
            mascaras: ['MÁSCARA OMEN', 'MÁSCARA VIPER', 'MÁSCARA YORU', 'MÁSCARA CYPHER'],
        },
        img: 'https://makerworld.bblmw.com/makerworld/model/US4d9e136c3df811/design/2025-02-16_e8c4a0b5b82d2.jpg?x-oss-process=image/resize,w_1000/format,webp',
    },
    cod: {
        cor: '#23262b',
        titulo: 'CALL OF DUTY',
        banner: 'https://cdn2.steamgriddb.com/thumb/bf0ff26ebab44b083822745e7422ab00.jpg',
        itens: {
            figures: ['GHOST', 'CAPTAIN PRICE', 'SOAP', 'KONIG'],
            maquetes: ['NUKETOWN', 'SHIPMENT', 'RUST', 'VERDANSK'],
            mascaras: ['MÁSCARA GHOST', 'MÁSCARA KONIG', 'MÁSCARA TÁTICA', 'CAPACETE NVG'],
        },
        img: 'https://makerworld.bblmw.com/makerworld/model/US4d9e136c3df811/design/2025-02-16_e8c4a0b5b82d2.jpg?x-oss-process=image/resize,w_1000/format,webp',
    },
    fortnite: {
        cor: '#195484',
        titulo: 'FORTNITE',
        banner: 'https://cdn2.steamgriddb.com/thumb/bf0ff26ebab44b083822745e7422ab00.jpg',
        itens: {
            figures: ['PEELY', 'MIDAS', 'DRIFT', 'RAVEN'],
            maquetes: ['ÔNIBUS DE BATALHA', 'TORRES TORTAS', 'LLAMA LOOT', 'ILHA 3D'],
            mascaras: ['MÁSCARA DRIFT', 'MÁSCARA MARSHMELLO', 'MÁSCARA OMEGA', 'MÁSCARA RAVEN'],
        },
        img: 'https://makerworld.bblmw.com/makerworld/model/US4d9e136c3df811/design/2025-02-16_e8c4a0b5b82d2.jpg?x-oss-process=image/resize,w_1000/format,webp',
    },
};

function renderizarBlocos(nomes, imgUrl) {
    return nomes
        .map(
            (nome) => `
            <div class="bloco">
                <div class="bloco-img">
                    <img src="${imgUrl}" alt="${nome}">
                </div>
                <p>${nome}</p>
            </div>`
        )
        .join('');
}

function renderizarGameExtra(chave) {
    const dados = gamesExtras[chave];
    if (!dados) return '';
    return `
        <div class="titulo">
            <h2 class="titulo-texto-fallback">${dados.titulo}</h2>
        </div>
        <div class="container">
            <div class="banner">
                <img src="${dados.banner}" alt="Banner ${dados.titulo}">
            </div>
            <div class="itens">
                <nav>
                    <a href="#section-games" class="subtab-ativa" onclick="navGameExtra('${chave}', 'figures'); return false;">FIGURES</a>
                    <a href="#section-games" onclick="navGameExtra('${chave}', 'maquetes'); return false;">MAQUETES</a>
                    <a href="#section-games" onclick="navGameExtra('${chave}', 'mascaras'); return false;">MASCARAS</a>
                </nav>
                <div class="itens-conteudo">
                    ${renderizarBlocos(dados.itens.figures, dados.img)}
                </div>
            </div>
        </div>
        <style>.section-games { background-color: ${dados.cor}; }</style>
    `;
}

function gameClick(valor, el) {
    const pag = document.getElementById('conteudo_game');
    if (!pag) return;

    marcarAbaAtiva('.games-nav', el || document.querySelector(`.games-nav .${valor}`));

    let conteudo = '';
    switch (valor) {
        case 'cs':
            conteudo = typeof cs !== 'undefined' ? cs : '';
            break;
        case 'god':
            conteudo = typeof god !== 'undefined' ? god : '';
            break;
        case 'hollow':
            conteudo = typeof hollow !== 'undefined' ? hollow : '';
            break;
        case 'tf':
            conteudo = typeof tf !== 'undefined' ? tf : '';
            break;
        case 'lol':
            conteudo = typeof lol !== 'undefined' ? lol : '';
            break;
        case 'valorant':
        case 'cod':
        case 'fortnite':
            conteudo = renderizarGameExtra(valor);
            break;
    }

    if (conteudo) {
        pag.dataset.subtemaAtual = valor;
        pag.innerHTML = conteudo;
        prepararSubtabsGames();
    }
}

function atualizarItensGame(html, tipo) {
    const pag = document.querySelector('#conteudo_game .itens-conteudo');
    if (pag) pag.innerHTML = html;
    marcarSubtabAtiva('#conteudo_game', tipo);
}

function navGameExtra(chave, tipo) {
    const dados = gamesExtras[chave];
    if (!dados) return;
    atualizarItensGame(renderizarBlocos(dados.itens[tipo] || dados.itens.figures, dados.img), tipo);
}

function navCs(valor) {
    const mapa = { figures: csFigure, maquetes: csMaquete, mascaras: csMascara };
    if (mapa[valor]) atualizarItensGame(mapa[valor], valor);
}

function navGod(valor) {
    const mapa = { figures: godFigure, maquetes: godMaquete, mascaras: godMascara };
    if (mapa[valor]) atualizarItensGame(mapa[valor], valor);
}

function navTf(valor) {
    const mapa = { figures: tfFigure, maquetes: tfMaquete, mascaras: tfMascara };
    if (mapa[valor]) atualizarItensGame(mapa[valor], valor);
}

function navHollow(valor) {
    const mapa = { figures: hollowFigure, maquetes: hollowMaquete, mascaras: hollowMascara };
    if (mapa[valor]) atualizarItensGame(mapa[valor], valor);
}

function navLol(valor) {
    const mapa = { figures: lolFigure, maquetes: lolMaquete, mascaras: lolMascara };
    if (mapa[valor]) atualizarItensGame(mapa[valor], valor);
}

// ==========================================================
// SEÇÃO COMICS 3D (MARVEL / DC)
// ==========================================================
const comicsDados = {
    marvel: {
        cor: 'rgb(82, 0, 0)',
        logo: 'https://upload.wikimedia.org/wikipedia/commons/b/b9/Marvel_Logo.svg',
        alt: 'Logo Marvel',
        banner: 'https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcTP94EBsb34Q6cxmYZp52e_zFzoexasXPwgxjWP7HMKMISz3FrBqyseT5k&s=10',
        img: 'https://makerworld.bblmw.com/makerworld/model/US4d9e136c3df811/design/2025-02-16_e8c4a0b5b82d2.jpg?x-oss-process=image/resize,w_1000/format,webp',
        itens: {
            figures: ['HOMEM-ARANHA', 'HOMEM DE FERRO', 'DEADPOOL', 'WOLVERINE'],
            maquetes: ['TORRE DOS VINGADORES', 'SANCTUM SANCTORUM', 'NAVE MILANO', 'WAKANDA'],
            mascaras: ['CAPACETE IRON MAN', 'MÁSCARA DEADPOOL', 'MÁSCARA SPIDER-MAN', 'CAPACETE STAR-LORD'],
        },
    },
    dc: {
        cor: '#0f2a66',
        logo: 'https://upload.wikimedia.org/wikipedia/commons/3/3d/DC_Comics_logo.svg',
        alt: 'Logo DC Comics',
        banner: 'https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcTP94EBsb34Q6cxmYZp52e_zFzoexasXPwgxjWP7HMKMISz3FrBqyseT5k&s=10',
        img: 'https://makerworld.bblmw.com/makerworld/model/US4d9e136c3df811/design/2025-02-16_e8c4a0b5b82d2.jpg?x-oss-process=image/resize,w_1000/format,webp',
        itens: {
            figures: ['BATMAN', 'CORINGA', 'SUPERMAN', 'MULHER-MARAVILHA'],
            maquetes: ['BATCAVERNA', 'GOTHAM CITY', 'BATMÓVEL 1989', 'FORTALEZA DA SOLIDÃO'],
            mascaras: ['CAPUZ BATMAN', 'CAPACETE RED HOOD', 'ELMO DR. DESTINO', 'MÁSCARA EXTERMÍNIO'],
        },
    },
};

let comicAtual = 'marvel';

function comicClick(valor, el) {
    const dados = comicsDados[valor];
    const secao = document.getElementById('section-comics');
    const container = document.getElementById('conteudo_comic');
    if (!dados || !secao || !container) return;

    comicAtual = valor;
    marcarAbaAtiva('.comics-nav', el || document.querySelector(`.comics-nav .${valor}`));
    secao.style.backgroundColor = dados.cor;

    const logoImg = container.querySelector('.titulo img');
    if (logoImg) {
        logoImg.src = dados.logo;
        logoImg.alt = dados.alt;
    }

    navComic('figures');
}

function navComic(tipo) {
    const dados = comicsDados[comicAtual];
    const grid = document.getElementById('itens-conteudo-comics');
    if (!dados || !grid) return;
    grid.innerHTML = renderizarBlocos(dados.itens[tipo] || dados.itens.figures, dados.img);
    marcarSubtabAtiva('#conteudo_comic', tipo);
}

// ==========================================================
// SEÇÃO GABINETES CUSTOMIZADOS (JOGO / SÉRIE / ANIME / FILME)
// ==========================================================
const gabinetesDados = {
    jogo: {
        cor: '#34343c',
        titulo: 'TEMA: GAMES',
        img: 'https://makerworld.bblmw.com/makerworld/model/US4d9e136c3df811/design/2025-02-16_e8c4a0b5b82d2.jpg?x-oss-process=image/resize,w_1000/format,webp',
        itens: {
            figures: ['SUPORTE GPU GAMER', 'COVER FONTE RGB', 'GRADE FRONTAL 3D', 'MINI FIGURE INTERNA'],
            maquetes: ['CENÁRIO CYBERPUNK', 'PORTAL DO NETHER', 'MUNDO DE RUNETERRA', 'BASE DE EXPOSIÇÃO'],
            mascaras: ['FRONTAL TEMÁTICO', 'FAN GRILL PERSONALIZADA', 'PLACA BACKPLATE', 'LOGO 3D ILUMINADO'],
        },
    },
    serie: {
        cor: '#1f2d47',
        titulo: 'TEMA: SÉRIES',
        img: 'https://makerworld.bblmw.com/makerworld/model/US4d9e136c3df811/design/2025-02-16_e8c4a0b5b82d2.jpg?x-oss-process=image/resize,w_1000/format,webp',
        itens: {
            figures: ['STRANGER THINGS', 'THE MANDALORIAN', 'BREAKING BAD', 'THE LAST OF US'],
            maquetes: ['MUNDO INVERTIDO', 'NAVE RAZOR CREST', 'LABORATÓRIO 3D', 'CENÁRIO APOCALÍPTICO'],
            mascaras: ['FAN GRILL SÉRIE', 'BACKPLATE CUSTOM', 'COVER LATERAL 3D', 'SUPORTE HEADSET'],
        },
    },
    anime: {
        cor: '#362052',
        titulo: 'TEMA: ANIMES',
        img: 'https://makerworld.bblmw.com/makerworld/model/US4d9e136c3df811/design/2025-02-16_e8c4a0b5b82d2.jpg?x-oss-process=image/resize,w_1000/format,webp',
        itens: {
            figures: ['DRAGON BALL', 'NARUTO', 'ONE PIECE', 'DEMON SLAYER'],
            maquetes: ['GOING MERRY 3D', 'TORRE KARIN', 'VILA DA FOLHA', 'CASTELO INFINITO'],
            mascaras: ['MÁSCARA ANBU GRILL', 'ESFERAS DO DRAGÃO', 'BACKPLATE ANIME', 'SUPORTE KATANA'],
        },
    },
    filme: {
        cor: '#173835',
        titulo: 'TEMA: FILMES',
        img: 'https://makerworld.bblmw.com/makerworld/model/US4d9e136c3df811/design/2025-02-16_e8c4a0b5b82d2.jpg?x-oss-process=image/resize,w_1000/format,webp',
        itens: {
            figures: ['STAR WARS', 'SENHOR DOS ANÉIS', 'JURASSIC PARK', 'CYBERDYNE T-800'],
            maquetes: ['ESTRELA DA MORTE', 'PORTÃO JURASSIC', 'TORRE BARAD-DÛR', 'DELOREAN 3D'],
            mascaras: ['CAPACETE VADER GRILL', 'BACKPLATE CINEMA', 'LOGO CLÁSSICO 3D', 'SUPORTE GPU TEMÁTICO'],
        },
    },
};

let gabineteAtual = 'jogo';

function gabineteClick(valor, el) {
    const dados = gabinetesDados[valor];
    const secao = document.getElementById('section-gabinetes');
    const container = document.getElementById('conteudo_gabinete');
    if (!dados || !secao || !container) return;

    gabineteAtual = valor;
    marcarAbaAtiva('.gabinetes-nav', el);
    secao.style.backgroundColor = dados.cor;

    const tituloBox = container.querySelector('.titulo');
    if (tituloBox) {
        tituloBox.innerHTML = `<h2 class="titulo-texto-fallback">${dados.titulo}</h2>`;
    }

    navGabinete('figures');
}

function navGabinete(tipo) {
    const dados = gabinetesDados[gabineteAtual];
    const grid = document.getElementById('itens-conteudo-gabinetes');
    if (!dados || !grid) return;
    grid.innerHTML = renderizarBlocos(dados.itens[tipo] || dados.itens.figures, dados.img);
    marcarSubtabAtiva('#conteudo_gabinete', tipo);
}

// ==========================================================
// CLIQUE NOS CARDS DAS VITRINES -> PÁGINA DINÂMICA DO PRODUTO
// ==========================================================
const mapaSlugPorSubtema = {
    cs: 'operador-tatico-cs2-figure-3d',
    god: 'kratos-god-of-war-machado-leviathan',
    lol: 'jinx-league-of-legends-escultura-3d',
    hollow: 'hollow-knight-diorama-cristais-hallownest',
    cod: 'ghost-call-of-duty-warzone-estatua-3d',
    fortnite: 'drift-fortnite-lhama-loot-figure-3d',
    tf: 'operador-tatico-cs2-figure-3d',
    valorant: 'jinx-league-of-legends-escultura-3d',
    marvel: 'mascara-cosplay-mercenario-marvel-1-1',
    dc: 'batman-dc-estatua-3d-gargula-gotham',
    jogo: 'kit-gabinete-suporte-gpu-fan-grills-3d',
    serie: 'maquete-diorama-personalizado-sob-encomenda',
    anime: 'hollow-knight-diorama-cristais-hallownest',
    filme: 'rocky-balboa-classico-figure-3d',
};

document.addEventListener('click', (event) => {
    const bloco = event.target.closest('.vitrine-tematica .bloco');
    if (!bloco) return;

    if (bloco.dataset.slug) {
        window.location.href = `/produto/${bloco.dataset.slug}/`;
        return;
    }

    const vitrineConteudo = bloco.closest('.vitrine-conteudo');
    let subtema = vitrineConteudo?.dataset.subtemaAtual || '';
    if (vitrineConteudo?.id === 'conteudo_comic') subtema = comicAtual;
    if (vitrineConteudo?.id === 'conteudo_gabinete') subtema = gabineteAtual;

    if (typeof vitrinesProdutos !== 'undefined' && vitrinesProdutos[subtema]?.length) {
        window.location.href = vitrinesProdutos[subtema][0].url;
        return;
    }

    const slugFallback = mapaSlugPorSubtema[subtema] || 'jinx-league-of-legends-escultura-3d';
    window.location.href = `/produto/${slugFallback}/`;
});


// ==========================================================
// ROLAGEM HORIZONTAL DAS PRATELEIRAS (SETAS + ARRASTE NO MOUSE)
// ==========================================================
function rolarTrilha(idTrilha, direcao) {
    const trilha = document.getElementById(idTrilha);
    if (!trilha) return;
    const passo = Math.max(280, Math.round(trilha.clientWidth * 0.78));
    trilha.scrollBy({ left: direcao * passo, behavior: 'smooth' });
}

document.addEventListener('DOMContentLoaded', () => {
    document.querySelectorAll('.trilha-horizontal').forEach((trilha) => {
        let isDown = false;
        let moveu = false;
        let startX = 0;
        let scrollInicial = 0;

        trilha.addEventListener('mousedown', (e) => {
            if (e.button !== 0) return;
            isDown = true;
            moveu = false;
            startX = e.pageX - trilha.offsetLeft;
            scrollInicial = trilha.scrollLeft;
        });

        window.addEventListener('mouseup', () => {
            if (!isDown) return;
            isDown = false;
            setTimeout(() => trilha.classList.remove('arrastando'), 0);
        });

        trilha.addEventListener('mousemove', (e) => {
            if (!isDown) return;
            const x = e.pageX - trilha.offsetLeft;
            const deslocamento = x - startX;
            if (Math.abs(deslocamento) > 6) {
                moveu = true;
                trilha.classList.add('arrastando');
                e.preventDefault();
                trilha.scrollLeft = scrollInicial - deslocamento * 1.25;
            }
        });

        trilha.addEventListener('click', (e) => {
            if (moveu) {
                e.preventDefault();
                e.stopPropagation();
                moveu = false;
            }
        }, true);
    });
});


// ==========================================================
// VITRINE NOVIDADES — ROLAGEM LENTA AUTOMÁTICA + MOUSE (RODA, ARRASTE E SETAS)
// ==========================================================
document.addEventListener('DOMContentLoaded', () => {
    const trilhaNov = document.getElementById('trilha-novidades');
    if (!trilhaNov) return;

    const btnPrev = document.getElementById('btn-novidades-prev');
    const btnNext = document.getElementById('btn-novidades-next');
    const btnToggle = document.getElementById('btn-novidades-toggle');

    const cardsOriginais = Array.from(trilhaNov.querySelectorAll('.novidade-card'));
    let larguraLoop = 0;

    // Clona o conjunto de cards para permitir loop infinito suave quando há itens suficientes
    if (cardsOriginais.length >= 4) {
        cardsOriginais.forEach((card) => {
            const clone = card.cloneNode(true);
            clone.dataset.clone = '1';
            clone.setAttribute('aria-hidden', 'true');
            clone.tabIndex = -1;
            trilhaNov.appendChild(clone);
        });
    }

    function recalcularLarguraLoop() {
        const primeiroOriginal = cardsOriginais[0];
        const primeiroClone = trilhaNov.querySelector('.novidade-card[data-clone="1"]');
        if (primeiroOriginal && primeiroClone) {
            larguraLoop = primeiroClone.offsetLeft - primeiroOriginal.offsetLeft;
        } else {
            larguraLoop = 0;
        }
    }

    recalcularLarguraLoop();
    window.addEventListener('resize', recalcularLarguraLoop);

    function normalizarPosicaoLoop() {
        if (larguraLoop <= 0) return;
        if (trilhaNov.scrollLeft >= larguraLoop) {
            trilhaNov.scrollLeft -= larguraLoop;
        } else if (trilhaNov.scrollLeft <= 0) {
            trilhaNov.scrollLeft += larguraLoop;
        }
    }

    let pausadoManual = false;
    let pausadoInteracao = false;
    let pausaTemporariaTimer = null;
    let acumuladorPx = 0;
    let ultimoFrame = null;
    const VELOCIDADE_PX_POR_SEGUNDO = 32; // Rolagem lenta e constante para a direita

    function pausarTemporariamente(ms = 1400) {
        pausadoInteracao = true;
        clearTimeout(pausaTemporariaTimer);
        pausaTemporariaTimer = setTimeout(() => {
            if (!trilhaNov.matches(':hover')) {
                pausadoInteracao = false;
            }
        }, ms);
    }

    function animarNovidades(timestamp) {
        if (ultimoFrame === null) ultimoFrame = timestamp;
        const dt = Math.min(64, timestamp - ultimoFrame);
        ultimoFrame = timestamp;

        if (!pausadoManual && !pausadoInteracao) {
            acumuladorPx += (VELOCIDADE_PX_POR_SEGUNDO * dt) / 1000;
            if (acumuladorPx >= 1) {
                const avanco = Math.trunc(acumuladorPx);
                acumuladorPx -= avanco;
                trilhaNov.scrollLeft += avanco;
                if (larguraLoop > 0 && trilhaNov.scrollLeft >= larguraLoop) {
                    trilhaNov.scrollLeft -= larguraLoop;
                }
            }
        }

        requestAnimationFrame(animarNovidades);
    }

    requestAnimationFrame(animarNovidades);

    // Pausa suave ao colocar o mouse sobre a trilha
    trilhaNov.addEventListener('mouseenter', () => {
        pausadoInteracao = true;
    });

    trilhaNov.addEventListener('mouseleave', () => {
        pausadoInteracao = false;
    });

    // Rolar horizontalmente com a roda do mouse sobre Novidades
    trilhaNov.addEventListener('wheel', (e) => {
        const delta = Math.abs(e.deltaY) >= Math.abs(e.deltaX) ? e.deltaY : e.deltaX;
        if (delta === 0) return;
        e.preventDefault();
        pausarTemporariamente(1200);

        if (larguraLoop > 0 && delta < 0 && trilhaNov.scrollLeft <= Math.abs(delta) + 2) {
            trilhaNov.scrollLeft += larguraLoop;
        }
        trilhaNov.scrollLeft += delta * 0.9;
        if (larguraLoop > 0 && trilhaNov.scrollLeft >= larguraLoop) {
            trilhaNov.scrollLeft -= larguraLoop;
        }
    }, { passive: false });

    // Touch em telas móveis
    trilhaNov.addEventListener('touchstart', () => {
        pausadoInteracao = true;
    }, { passive: true });

    trilhaNov.addEventListener('touchend', () => {
        normalizarPosicaoLoop();
        pausarTemporariamente(1800);
    }, { passive: true });

    // Botões Anterior / Próximo / Pausar
    function animarPassoManual(distancia) {
        pausarTemporariamente(1500);
        if (larguraLoop > 0 && distancia < 0 && trilhaNov.scrollLeft < Math.abs(distancia)) {
            trilhaNov.scrollLeft += larguraLoop;
        }
        trilhaNov.scrollBy({ left: distancia, behavior: 'smooth' });
        setTimeout(() => {
            if (larguraLoop > 0 && trilhaNov.scrollLeft >= larguraLoop) {
                trilhaNov.scrollLeft -= larguraLoop;
            }
        }, 450);
    }

    if (btnPrev) {
        btnPrev.addEventListener('click', () => animarPassoManual(-300));
    }

    if (btnNext) {
        btnNext.addEventListener('click', () => animarPassoManual(300));
    }

    if (btnToggle) {
        btnToggle.addEventListener('click', () => {
            pausadoManual = !pausadoManual;
            btnToggle.classList.toggle('pausado', pausadoManual);
            btnToggle.setAttribute('aria-pressed', String(pausadoManual));
            btnToggle.innerHTML = pausadoManual
                ? '<i class="fa-solid fa-play" aria-hidden="true"></i>'
                : '<i class="fa-solid fa-pause" aria-hidden="true"></i>';
        });
    }
});
