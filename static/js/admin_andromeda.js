document.addEventListener('DOMContentLoaded', () => {
    // 1. Destaca link ativo na barra superior do Admin
    const pathAtual = window.location.pathname;
    document.querySelectorAll('.adm-top-link:not(.adm-top-loja)').forEach((link) => {
        const href = link.getAttribute('href');
        if (!href) return;
        if (href === '/admin/' && pathAtual === '/admin/') {
            link.classList.add('ativo');
        } else if (href !== '/admin/' && pathAtual.startsWith(href)) {
            link.classList.add('ativo');
        }
    });

    // 2. Abas interativas no Dashboard
    const tabs = Array.from(document.querySelectorAll('.adm-tab'));
    const panes = Array.from(document.querySelectorAll('.adm-tab-pane'));
    const campoFiltro = document.getElementById('adm-filtro-rapido');

    function aplicarFiltroInstantaneo() {
        if (!campoFiltro) return;
        const termo = campoFiltro.value.trim().toLowerCase();
        const paneAtiva = document.querySelector('.adm-tab-pane.active');
        if (!paneAtiva) return;

        const itens = paneAtiva.querySelectorAll('.adm-filterable-row');
        itens.forEach((el) => {
            const texto = el.textContent.toLowerCase();
            el.style.display = !termo || texto.includes(termo) ? '' : 'none';
        });
    }

    tabs.forEach((tab) => {
        tab.addEventListener('click', () => {
            const targetId = tab.dataset.target;
            tabs.forEach((t) => {
                const isAtiva = t === tab;
                t.classList.toggle('active', isAtiva);
                t.setAttribute('aria-selected', String(isAtiva));
            });
            panes.forEach((p) => {
                p.classList.toggle('active', p.id === targetId);
            });
            aplicarFiltroInstantaneo();
        });
    });

    if (campoFiltro) {
        campoFiltro.addEventListener('input', aplicarFiltroInstantaneo);
    }

    // 3. Mostrar / ocultar senha na tela de login do Admin
    const btnToggleSenha = document.getElementById('btn-toggle-senha');
    const inputSenha = document.getElementById('id_password');
    if (btnToggleSenha && inputSenha) {
        btnToggleSenha.addEventListener('click', () => {
            const oculto = inputSenha.type === 'password';
            inputSenha.type = oculto ? 'text' : 'password';
            btnToggleSenha.innerHTML = oculto
                ? '<i class="fa-regular fa-eye-slash"></i>'
                : '<i class="fa-regular fa-eye"></i>';
        });
    }

    // 4. Pré-visualização instantânea ao editar caminho estático ou upload no formulário de Produto
    const inputStaticImg = document.getElementById('id_imagem_static');
    const inputUploadImg = document.getElementById('id_upload_imagem');
    const previewImg = document.querySelector('.field-preview_grande img');

    if (inputStaticImg && previewImg) {
        inputStaticImg.addEventListener('change', () => {
            const val = inputStaticImg.value.trim();
            if (!val) return;
            previewImg.src = val.startsWith('http') ? val : `/static/${val.replace(/^\/+/, '')}`;
        });
    }

    if (inputUploadImg && previewImg) {
        inputUploadImg.addEventListener('change', () => {
            const file = inputUploadImg.files?.[0];
            if (file) {
                previewImg.src = URL.createObjectURL(file);
            }
        });
    }
});
