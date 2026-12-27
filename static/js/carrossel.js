document.addEventListener('DOMContentLoaded', () => {
    const container = document.querySelector('.carrossel-container');
    const carrossel = document.querySelector('.carrossel');
    const btnAnterior = document.querySelector('.anterior');
    const btnProximo = document.querySelector('.proximo');
    const niveis = document.querySelectorAll('.nivel');
    const indicadores = Array.from(document.querySelectorAll('.carrossel-indicadores .indicador'));

    if (!carrossel || !niveis.length) return;

    let indiceAtual = 0;
    let intervaloAutoPlay = null;
    let touchStartX = 0;

    function atualizarCarrossel() {
        carrossel.style.transform = `translateX(-${indiceAtual * 100}%)`;
        indicadores.forEach((btn, i) => {
            btn.classList.toggle('ativo', i === indiceAtual);
        });
    }

    function irParaSlide(indice) {
        indiceAtual = (indice + niveis.length) % niveis.length;
        atualizarCarrossel();
    }

    function iniciarAutoPlay() {
        pararAutoPlay();
        intervaloAutoPlay = setInterval(() => {
            irParaSlide(indiceAtual + 1);
        }, 5000);
    }

    function pararAutoPlay() {
        if (intervaloAutoPlay) {
            clearInterval(intervaloAutoPlay);
            intervaloAutoPlay = null;
        }
    }

    if (btnAnterior) {
        btnAnterior.addEventListener('click', () => {
            irParaSlide(indiceAtual - 1);
            iniciarAutoPlay();
        });
    }

    if (btnProximo) {
        btnProximo.addEventListener('click', () => {
            irParaSlide(indiceAtual + 1);
            iniciarAutoPlay();
        });
    }

    indicadores.forEach((btn) => {
        btn.addEventListener('click', () => {
            const slide = parseInt(btn.dataset.slide, 10);
            if (!Number.isNaN(slide)) {
                irParaSlide(slide);
                iniciarAutoPlay();
            }
        });
    });

    if (container) {
        container.addEventListener('mouseenter', pararAutoPlay);
        container.addEventListener('mouseleave', iniciarAutoPlay);

        container.addEventListener('touchstart', (e) => {
            touchStartX = e.touches[0].clientX;
        }, { passive: true });

        container.addEventListener('touchend', (e) => {
            const deltaX = e.changedTouches[0].clientX - touchStartX;
            if (Math.abs(deltaX) > 45) {
                irParaSlide(deltaX > 0 ? indiceAtual - 1 : indiceAtual + 1);
                iniciarAutoPlay();
            }
        }, { passive: true });
    }

    atualizarCarrossel();
    iniciarAutoPlay();
});
