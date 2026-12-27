document.addEventListener('DOMContentLoaded', () => {
    const formatarBRL = (valor) =>
        valor.toLocaleString('pt-BR', { style: 'currency', currency: 'BRL' });

    const parseNumeroBR = (str) => {
        if (typeof str === 'number') return str;
        const limpo = String(str || '0').replace(/\s/g, '');
        if (limpo.includes(',') && limpo.includes('.')) {
            return parseFloat(limpo.replace(/\./g, '').replace(',', '.')) || 0;
        }
        return parseFloat(limpo.replace(',', '.')) || 0;
    };

    // ==========================================================
    // TOAST DE FEEDBACK
    // ==========================================================
    const toastEl = document.getElementById('produto-toast');
    let toastTimer = null;

    function mostrarToast(mensagem) {
        if (!toastEl) return;
        toastEl.textContent = mensagem;
        toastEl.classList.add('visivel');
        clearTimeout(toastTimer);
        toastTimer = setTimeout(() => {
            toastEl.classList.remove('visivel');
        }, 3500);
    }

    // ==========================================================
    // GALERIA DE IMAGENS + ZOOM + LIGHTBOX
    // ==========================================================
    const miniaturas = Array.from(document.querySelectorAll('.miniatura-btn'));
    const imagemGrande = document.getElementById('imagem-grande');
    const imagemZoom = document.getElementById('imagem-zoom');
    const zoomContainer = document.getElementById('zoom-container');
    const zoomLente = document.getElementById('zoom-lente');
    const contadorImagens = document.getElementById('contador-imagens');
    const btnAnterior = document.getElementById('btn-img-anterior');
    const btnProxima = document.getElementById('btn-img-proxima');

    const lightboxModal = document.getElementById('lightbox-modal');
    const lightboxImg = document.getElementById('lightbox-img');
    const lightboxContador = document.getElementById('lightbox-contador');
    const btnAbrirLightbox = document.getElementById('btn-abrir-lightbox');
    const btnFecharLightbox = document.getElementById('lightbox-fechar');
    const btnLightboxPrev = document.getElementById('lightbox-prev');
    const btnLightboxNext = document.getElementById('lightbox-next');

    const listaUrls = miniaturas.map((btn) => btn.dataset.src);
    let indiceAtual = 0;

    if (listaUrls.length <= 1) {
        if (btnAnterior) btnAnterior.style.display = 'none';
        if (btnProxima) btnProxima.style.display = 'none';
    }

    function selecionarImagem(indice) {
        if (!listaUrls.length) return;
        indiceAtual = (indice + listaUrls.length) % listaUrls.length;
        const url = listaUrls[indiceAtual];

        if (imagemGrande) imagemGrande.src = url;
        if (imagemZoom) imagemZoom.src = url;
        if (lightboxImg && lightboxModal?.classList.contains('aberto')) {
            lightboxImg.src = url;
        }

        miniaturas.forEach((btn, i) => {
            btn.classList.toggle('ativa', i === indiceAtual);
        });

        const textoContador = `${indiceAtual + 1} / ${listaUrls.length}`;
        if (contadorImagens) contadorImagens.textContent = textoContador;
        if (lightboxContador) lightboxContador.textContent = textoContador;
    }

    miniaturas.forEach((btn, index) => {
        btn.addEventListener('click', () => selecionarImagem(index));
        btn.addEventListener('mouseenter', () => selecionarImagem(index));
    });

    if (btnAnterior) {
        btnAnterior.addEventListener('click', (e) => {
            e.stopPropagation();
            selecionarImagem(indiceAtual - 1);
        });
    }

    if (btnProxima) {
        btnProxima.addEventListener('click', (e) => {
            e.stopPropagation();
            selecionarImagem(indiceAtual + 1);
        });
    }

    function esconderZoom() {
        if (zoomContainer) zoomContainer.style.display = 'none';
        if (zoomLente) zoomLente.style.display = 'none';
        if (imagemZoom) imagemZoom.style.transform = 'scale(1)';
    }

    if (imagemGrande && zoomContainer && imagemZoom) {
        imagemGrande.addEventListener('mousemove', (e) => {
            if (window.innerWidth <= 1120) return;

            const rect = imagemGrande.getBoundingClientRect();
            const x = Math.max(0, Math.min(e.clientX - rect.left, rect.width));
            const y = Math.max(0, Math.min(e.clientY - rect.top, rect.height));
            const xPercent = (x / rect.width) * 100;
            const yPercent = (y / rect.height) * 100;

            imagemZoom.style.transformOrigin = `${xPercent}% ${yPercent}%`;
            imagemZoom.style.transform = 'scale(2.6)';
            zoomContainer.style.display = 'block';

            if (zoomLente) {
                zoomLente.style.display = 'block';
                zoomLente.style.left = `${x}px`;
                zoomLente.style.top = `${y}px`;
            }
        });

        imagemGrande.addEventListener('mouseleave', esconderZoom);
        imagemGrande.addEventListener('click', abrirLightbox);
    }

    function abrirLightbox() {
        if (!lightboxModal || !lightboxImg || !listaUrls.length) return;
        esconderZoom();
        lightboxImg.src = listaUrls[indiceAtual];
        if (lightboxContador) {
            lightboxContador.textContent = `${indiceAtual + 1} / ${listaUrls.length}`;
        }
        lightboxModal.classList.add('aberto');
        lightboxModal.setAttribute('aria-hidden', 'false');
        document.body.style.overflow = 'hidden';
    }

    function fecharLightbox() {
        if (!lightboxModal) return;
        lightboxModal.classList.remove('aberto');
        lightboxModal.setAttribute('aria-hidden', 'true');
        document.body.style.overflow = '';
    }

    if (btnAbrirLightbox) {
        btnAbrirLightbox.addEventListener('click', (e) => {
            e.stopPropagation();
            abrirLightbox();
        });
    }

    if (btnFecharLightbox) btnFecharLightbox.addEventListener('click', fecharLightbox);
    if (btnLightboxPrev) btnLightboxPrev.addEventListener('click', () => selecionarImagem(indiceAtual - 1));
    if (btnLightboxNext) btnLightboxNext.addEventListener('click', () => selecionarImagem(indiceAtual + 1));

    if (lightboxModal) {
        lightboxModal.addEventListener('click', (e) => {
            if (e.target === lightboxModal) fecharLightbox();
        });
    }

    document.addEventListener('keydown', (e) => {
        if (!lightboxModal?.classList.contains('aberto')) return;
        if (e.key === 'Escape') fecharLightbox();
        if (e.key === 'ArrowLeft') selecionarImagem(indiceAtual - 1);
        if (e.key === 'ArrowRight') selecionarImagem(indiceAtual + 1);
    });

    // ==========================================================
    // VARIANTES DINÂMICAS (ESCALA + ACABAMENTO)
    // ==========================================================
    const blocoPrecoDados = document.getElementById('bloco-preco-dados');
    const descontoPct = parseNumeroBR(blocoPrecoDados?.dataset.descontoPct || '15');
    const precoBaseInicial = parseNumeroBR(blocoPrecoDados?.dataset.precoInicial || '499');

    const botoesEscala = Array.from(document.querySelectorAll('#opcoes-escala .opcao-btn'));
    const botoesAcabamento = Array.from(document.querySelectorAll('#opcoes-acabamento .opcao-btn'));
    const labelEscala = document.getElementById('label-escala');
    const labelAcabamento = document.getElementById('label-acabamento');
    const inputEscalaCod = document.getElementById('input-escala-cod');
    const inputAcabamentoCod = document.getElementById('input-acabamento-cod');

    const precoAtualEl = document.getElementById('preco-atual');
    const precoAntigoEl = document.getElementById('preco-antigo');
    const precoPixEl = document.getElementById('preco-pix');
    const precoParcelasEl = document.getElementById('preco-parcelas');

    const specDimensoes = document.getElementById('spec-dimensoes');
    const specPeso = document.getElementById('spec-peso');
    const specTinta = document.getElementById('spec-tinta');

    let estadoProduto = {
        precoBase: precoBaseInicial,
        adicionalAcabamento: 0,
    };

    function obterPrecoUnitarioAtual() {
        return Math.max(49, estadoProduto.precoBase + estadoProduto.adicionalAcabamento);
    }

    function atualizarPrecos() {
        const precoFinal = obterPrecoUnitarioAtual();
        const fatorDesc = Math.max(0.2, (100 - descontoPct) / 100);
        const precoAntigo = precoFinal / fatorDesc;
        const precoPix = precoFinal * 0.95;
        const valorParcela = precoFinal / 10;

        if (precoAtualEl) precoAtualEl.textContent = formatarBRL(precoFinal);
        if (precoAntigoEl) precoAntigoEl.textContent = formatarBRL(precoAntigo);
        if (precoPixEl) {
            precoPixEl.innerHTML = `ou <strong>${formatarBRL(precoPix)}</strong> no Pix (5% OFF)`;
        }
        if (precoParcelasEl) {
            precoParcelasEl.innerHTML = `Em até <strong>10x de ${formatarBRL(valorParcela)}</strong> sem juros no cartão`;
        }
    }

    botoesEscala.forEach((btn) => {
        btn.addEventListener('click', () => {
            botoesEscala.forEach((b) => b.classList.remove('selecionada'));
            btn.classList.add('selecionada');

            estadoProduto.precoBase = parseNumeroBR(btn.dataset.preco) || precoBaseInicial;
            if (inputEscalaCod && btn.dataset.cod) inputEscalaCod.value = btn.dataset.cod;
            if (labelEscala && btn.dataset.escala) labelEscala.textContent = btn.dataset.escala;
            if (specDimensoes && btn.dataset.dimensao) specDimensoes.textContent = btn.dataset.dimensao;
            if (specPeso && btn.dataset.peso) specPeso.textContent = btn.dataset.peso;

            atualizarPrecos();
        });
    });

    botoesAcabamento.forEach((btn) => {
        btn.addEventListener('click', () => {
            botoesAcabamento.forEach((b) => b.classList.remove('selecionada'));
            btn.classList.add('selecionada');

            estadoProduto.adicionalAcabamento = parseNumeroBR(btn.dataset.adicional);
            if (inputAcabamentoCod && btn.dataset.cod) inputAcabamentoCod.value = btn.dataset.cod;
            if (labelAcabamento && btn.dataset.acabamento) labelAcabamento.textContent = btn.dataset.acabamento;
            if (specTinta && btn.dataset.tinta) specTinta.textContent = btn.dataset.tinta;

            atualizarPrecos();
        });
    });

    // ==========================================================
    // QUANTIDADE, CARRINHO AJAX E COMPRAR AGORA
    // ==========================================================
    const formCompra = document.getElementById('form-compra-produto');
    const inputComprarAgora = document.getElementById('input-comprar-agora');
    const inputQtd = document.getElementById('input-quantidade');
    const btnQtdMenos = document.getElementById('btn-qtd-menos');
    const btnQtdMais = document.getElementById('btn-qtd-mais');
    const btnAddCarrinho = document.getElementById('btn-add-carrinho');
    const btnComprarAgora = document.getElementById('btn-comprar-agora');
    const btnFavoritar = document.getElementById('btn-favoritar');
    const btnCompartilhar = document.getElementById('btn-compartilhar');

    if (btnQtdMenos && inputQtd) {
        btnQtdMenos.addEventListener('click', () => {
            const atual = parseInt(inputQtd.value, 10) || 1;
            if (atual > 1) inputQtd.value = atual - 1;
        });
    }

    if (btnQtdMais && inputQtd) {
        btnQtdMais.addEventListener('click', () => {
            const atual = parseInt(inputQtd.value, 10) || 1;
            if (atual < 10) inputQtd.value = atual + 1;
        });
    }

    if (btnComprarAgora && inputComprarAgora) {
        btnComprarAgora.addEventListener('click', () => {
            inputComprarAgora.value = '1';
        });
    }

    if (btnAddCarrinho && inputComprarAgora && formCompra) {
        btnAddCarrinho.addEventListener('click', async (e) => {
            e.preventDefault();
            inputComprarAgora.value = '0';
            try {
                const resp = await fetch(formCompra.action, {
                    method: 'POST',
                    headers: { 'X-Requested-With': 'XMLHttpRequest' },
                    body: new FormData(formCompra),
                });
                if (resp.ok) {
                    const dados = await resp.json();
                    const badgeNav = document.getElementById('nav-cart-count');
                    if (badgeNav && typeof dados.total_itens !== 'undefined') {
                        badgeNav.textContent = dados.total_itens;
                    }
                    mostrarToast(dados.mensagem || '✓ Produto adicionado ao carrinho!');
                } else {
                    formCompra.submit();
                }
            } catch {
                formCompra.submit();
            }
        });
    }

    if (btnFavoritar) {
        btnFavoritar.addEventListener('click', () => {
            const ativo = btnFavoritar.classList.toggle('favoritado');
            btnFavoritar.setAttribute('aria-pressed', String(ativo));
            mostrarToast(ativo ? '❤ Produto salvo nos seus favoritos!' : 'Produto removido dos favoritos.');
        });
    }

    if (btnCompartilhar) {
        btnCompartilhar.addEventListener('click', async () => {
            try {
                await navigator.clipboard.writeText(window.location.href);
                mostrarToast('🔗 Link do produto copiado!');
            } catch {
                mostrarToast('Copie o link na barra do navegador para compartilhar.');
            }
        });
    }

    // ==========================================================
    // SIMULADOR DE FRETE POR CEP
    // ==========================================================
    const inputCep = document.getElementById('input-cep');
    const btnCalcularFrete = document.getElementById('btn-calcular-frete');
    const freteResultado = document.getElementById('frete-resultado');

    if (inputCep) {
        inputCep.addEventListener('input', () => {
            const numeros = inputCep.value.replace(/\D/g, '').slice(0, 8);
            inputCep.value = numeros.length > 5 ? `${numeros.slice(0, 5)}-${numeros.slice(5)}` : numeros;
        });

        inputCep.addEventListener('keydown', (e) => {
            if (e.key === 'Enter') {
                e.preventDefault();
                btnCalcularFrete?.click();
            }
        });
    }

    if (btnCalcularFrete && inputCep && freteResultado) {
        btnCalcularFrete.addEventListener('click', () => {
            const cepLimpo = inputCep.value.replace(/\D/g, '');
            if (cepLimpo.length !== 8) {
                freteResultado.hidden = false;
                freteResultado.innerHTML = `<div class="frete-opcao" style="color:#dc0000;">Digite um CEP válido com 8 números.</div>`;
                return;
            }

            const primeiroDigito = parseInt(cepLimpo[0], 10);
            const sedexDias = primeiroDigito <= 2 ? '2 a 4 dias úteis' : '4 a 6 dias úteis';
            const pacDias = primeiroDigito <= 2 ? '5 a 8 dias úteis' : '8 a 12 dias úteis';
            const sedexValor = primeiroDigito <= 2 ? 'R$ 29,90' : 'R$ 44,90';
            const pacValor = primeiroDigito <= 2 ? 'R$ 18,90' : 'R$ 26,90';

            freteResultado.hidden = false;
            freteResultado.innerHTML = `
                <div class="frete-opcao">
                    <div><strong>1ª Compra Andrômeda (Envio Padrão)</strong><br><small>Entrega em ${pacDias} após produção</small></div>
                    <span class="frete-gratis">GRÁTIS</span>
                </div>
                <div class="frete-opcao">
                    <div><strong>Correios PAC</strong><br><small>Entrega em ${pacDias} após produção</small></div>
                    <strong>${pacValor}</strong>
                </div>
                <div class="frete-opcao">
                    <div><strong>Correios SEDEX</strong><br><small>Entrega em ${sedexDias} após produção</small></div>
                    <strong>${sedexValor}</strong>
                </div>
            `;
        });
    }

    // ==========================================================
    // ABAS (DESCRIÇÃO / CUIDADOS / AVALIAÇÕES)
    // ==========================================================
    const abasBtns = Array.from(document.querySelectorAll('.aba-btn'));
    const abasConteudos = Array.from(document.querySelectorAll('.aba-conteudo'));
    const linkAvaliacoes = document.getElementById('link-avaliacoes');

    function ativarAba(nomeAba) {
        abasBtns.forEach((btn) => {
            const ativa = btn.dataset.aba === nomeAba;
            btn.classList.toggle('ativa', ativa);
            btn.setAttribute('aria-selected', String(ativa));
        });

        abasConteudos.forEach((painel) => {
            painel.classList.toggle('ativa', painel.id === `conteudo-${nomeAba}`);
        });
    }

    abasBtns.forEach((btn) => {
        btn.addEventListener('click', () => ativarAba(btn.dataset.aba));
    });

    if (linkAvaliacoes) {
        linkAvaliacoes.addEventListener('click', (e) => {
            e.preventDefault();
            ativarAba('avaliacoes');
            document.getElementById('aba-avaliacoes')?.scrollIntoView({ behavior: 'smooth', block: 'start' });
        });
    }

    if (window.location.hash === '#aba-avaliacoes') {
        ativarAba('avaliacoes');
    }

    atualizarPrecos();
});
