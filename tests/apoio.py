"""Apoio dos testes: caminhos, e uma página aberta no protótipo que registra erros,
requisições de rede e violações da política de segurança (CSP)."""
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
INDEX = RAIZ / "index.html"

# Registra violações da CSP dentro da página. Roda antes de qualquer script do protótipo.
OUVIR_VIOLACOES_CSP = """
window.__violacoes = [];
document.addEventListener('securitypolicyviolation', (e) => {
  window.__violacoes.push(e.violatedDirective + ' ' + (e.blockedURI || 'inline'));
});
"""

# Controles que a pessoa toca ou clica, visíveis e não bloqueados.
CONTROLES_VISIVEIS = """() => {
  const sel = '#app button, #app a[href], #app label, #app input:not([type=radio]):not([type=checkbox]), #app select, #app textarea, #app [tabindex]:not([tabindex="-1"])';
  const saida = [];
  document.querySelectorAll(sel).forEach((e) => {
    if (e.closest('.splash') || e.closest('[hidden]') || e.closest('[inert]')) return;
    // O rótulo de um campo de texto é só legenda: quem recebe o toque é o campo. Já o rótulo
    // de uma opção (rádio ou caixa) é o próprio alvo de toque.
    if (e.tagName === 'LABEL' && !(e.control && ['radio', 'checkbox'].includes(e.control.type))) return;
    const cs = getComputedStyle(e);
    if (cs.display === 'none' || cs.visibility === 'hidden') return;
    const r = e.getBoundingClientRect();
    if (r.width === 0 || r.height === 0) return;
    saida.push({ nome: (e.innerText || e.getAttribute('aria-label') || e.id || e.tagName).trim().slice(0, 30),
                 largura: Math.round(r.width * 10) / 10, altura: Math.round(r.height * 10) / 10 });
  });
  return saida;
}"""


class App:
    """Uma página aberta no protótipo."""

    def __init__(self, contexto, url, esperar_abertura=True):
        self.pagina = contexto.new_page()
        self.erros_js = []
        self.erros_console = []
        self.requisicoes = []
        self.pagina.on("pageerror", lambda e: self.erros_js.append(str(e)))
        self.pagina.on("console", lambda m: self.erros_console.append(m.text) if m.type == "error" else None)
        self.pagina.on("request", lambda r: self.requisicoes.append(r.url))
        self.pagina.add_init_script(OUVIR_VIOLACOES_CSP)
        self.pagina.goto(url)
        if esperar_abertura:
            # A abertura com a logo some sozinha em cerca de 2 s.
            self.pagina.locator("#splash").wait_for(state="hidden", timeout=8000)

    # --- ações -------------------------------------------------------------
    def tocar(self, alvo, espera=250):
        """Toca no centro do elemento (seletor ou locator), rolando a tela até ele."""
        elemento = (self.pagina.locator(alvo) if isinstance(alvo, str) else alvo).first
        # Centraliza o elemento: o aviso "Bloco salvo." e a barra inferior ficam nas bordas da tela.
        elemento.evaluate("e => e.scrollIntoView({ block: 'center' })")
        caixa = elemento.bounding_box()
        self.pagina.mouse.click(caixa["x"] + caixa["width"] / 2, caixa["y"] + caixa["height"] / 2)
        self.pagina.wait_for_timeout(espera)

    def preencher(self, seletor, texto):
        self.pagina.locator(seletor).fill(texto)

    def ir_para(self, estado, espera=500):
        """Atalhos T1.1 a T3.2 do guia do protótipo (o mesmo que o botão do guia faz)."""
        self.pagina.evaluate(
            "c => document.querySelector('[data-go=\"' + c + '\"]').click()", estado
        )
        self.pagina.wait_for_timeout(espera)

    def cadastrar_bloco(self, materia, titulo):
        self.tocar('button[data-nav="content"]')
        self.tocar("#btn-add")
        self.preencher("#f-materia", materia)
        self.preencher("#f-titulo", titulo)
        self.tocar('label[for="dur-15"]')
        self.tocar('label[for="cat-Leitura"]')
        self.tocar("#btn-save")

    def fazer_as_tres_tarefas(self):
        self.tocar('label[for="t15"]')
        self.tocar("#btn-done", espera=600)
        self.cadastrar_bloco("Banco de Dados", "Revisar modelo relacional")

    # --- leituras ----------------------------------------------------------
    def texto(self):
        return self.pagina.inner_text("#app")

    def violacoes_csp(self):
        return self.pagina.evaluate("window.__violacoes")
