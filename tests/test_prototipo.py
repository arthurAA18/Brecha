"""Testes do protótipo Brecha.

Os testes estáticos leem o index.html; os dinâmicos abrem o protótipo no Chromium
(Playwright) com a política de segurança (CSP) ligada, como o visitante veria.
"""
import importlib.util
import re

import pytest

from apoio import CONTROLES_VISIVEIS, INDEX, RAIZ


def _html():
    return INDEX.read_text(encoding="utf-8")


def _ferramenta_csp():
    spec = importlib.util.spec_from_file_location("csp", RAIZ / "tools" / "csp.py")
    modulo = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(modulo)
    return modulo


# ----------------------------------------------------------------------------
# Segurança: política de conteúdo (estático)
# ----------------------------------------------------------------------------
def test_csp_confere_com_o_script_embutido():
    csp, html = _ferramenta_csp(), _html()
    assert csp.current_policy(html) == csp.expected_policy(html), (
        "A CSP não confere com o <script> do index.html. Rode: python tools/csp.py --write"
    )


def test_csp_nao_foi_enfraquecida():
    politica = _ferramenta_csp().current_policy(_html())
    diretivas = dict(d.strip().split(" ", 1) for d in politica.split(";"))
    for nome in ("default-src", "connect-src", "form-action", "base-uri", "object-src", "frame-src"):
        assert diretivas[nome] == "'none'", f"{nome} deveria ser 'none'"
    assert "'unsafe-inline'" not in diretivas["script-src"]
    assert "'unsafe-eval'" not in politica
    assert "*" not in politica
    assert re.fullmatch(r"('sha256-[A-Za-z0-9+/=]+' ?)+", diretivas["script-src"])


def test_html_nao_carrega_nada_de_fora():
    html = _html()
    assert not re.search(r"<script[^>]+\ssrc\s*=", html, re.I), "script externo"
    assert not re.search(r"<link[^>]+rel=[\"']?stylesheet", html, re.I), "CSS externo"
    assert "@import" not in html
    assert not re.search(r"(src|href)\s*=\s*[\"']https?:", html, re.I), "recurso externo"
    assert not re.search(r"url\(\s*[\"']?https?:", html, re.I), "url() externa"


def test_zoom_do_navegador_nao_e_bloqueado():
    viewport = re.search(r'<meta name="viewport" content="([^"]*)"', _html()).group(1)
    assert "user-scalable=no" not in viewport.replace(" ", "")
    assert "maximum-scale" not in viewport


def test_idioma_e_titulo_declarados():
    html = _html()
    assert '<html lang="pt-BR">' in html
    assert re.search(r"<title>[^<]+</title>", html)


# ----------------------------------------------------------------------------
# Segurança: comportamento no navegador
# ----------------------------------------------------------------------------
@pytest.mark.parametrize("origem", ["arquivo", "http"])
def test_abre_e_funciona_sem_violar_a_csp(abrir, url_arquivo, url_http, origem):
    app = abrir(url_arquivo if origem == "arquivo" else url_http)
    app.fazer_as_tres_tarefas()
    assert app.erros_js == []
    assert app.erros_console == []
    assert app.violacoes_csp() == []


@pytest.mark.parametrize("origem", ["arquivo", "http"])
def test_nenhuma_requisicao_de_rede(abrir, url_arquivo, url_http, origem):
    url = url_arquivo if origem == "arquivo" else url_http
    app = abrir(url)
    app.fazer_as_tres_tarefas()
    de_fora = [u for u in app.requisicoes if u != url and not u.startswith("data:")]
    assert de_fora == [], f"requisições além do próprio arquivo: {de_fora}"


def test_nao_guarda_nada_no_aparelho(abrir, url_http):
    app = abrir(url_http)
    app.fazer_as_tres_tarefas()
    contagens = app.pagina.evaluate(
        """async () => ({
            cookie: document.cookie,
            local: localStorage.length,
            sessao: sessionStorage.length,
            bancos: indexedDB.databases ? (await indexedDB.databases()).length : 0,
            caches: window.caches ? (await caches.keys()).length : 0,
        })"""
    )
    assert contagens == {"cookie": "", "local": 0, "sessao": 0, "bancos": 0, "caches": 0}
    assert app.pagina.context.cookies() == []


PAYLOADS = [
    ('<img src=x onerror="window.__xss=1">', "Matéria <b>1</b>"),
    ('"><script>window.__xss=2</script>', "Título \"aspas\" e 'apóstrofo'"),
    ("<svg onload=window.__xss=4>", "&lt;i&gt; &amp; texto"),
]


@pytest.mark.parametrize("titulo,materia", PAYLOADS)
def test_texto_digitado_nao_executa_codigo(abrir, titulo, materia):
    """O que a pessoa digita é escapado em todos os lugares onde reaparece:
    lista, formulário de edição e confirmação de exclusão."""
    app = abrir()
    scripts_antes = app.pagina.evaluate("document.scripts.length")

    def limpo(onde):
        assert app.pagina.evaluate("window.__xss") is None, f"código executou ({onde})"
        assert app.pagina.locator('img[src="x"]').count() == 0, f"<img> injetada ({onde})"
        assert app.pagina.evaluate("document.scripts.length") == scripts_antes, f"<script> injetado ({onde})"

    app.cadastrar_bloco(materia, titulo)
    app.pagina.wait_for_timeout(300)
    assert titulo in app.texto(), "o texto digitado deve aparecer literalmente na lista"
    limpo("lista")

    linha = app.pagina.locator('[id^="row-"]', has_text=titulo).first
    app.tocar(linha.locator('button[data-act="edit"]'), espera=400)
    assert app.pagina.input_value("#f-titulo") == titulo, "o campo deve vir preenchido com o texto exato"
    limpo("edição")

    app.tocar("#btn-back")
    linha = app.pagina.locator('[id^="row-"]', has_text=titulo).first
    app.tocar(linha.locator('button[data-act="ask-del"]'), espera=400)
    assert titulo in app.texto(), "a confirmação de exclusão deve mostrar o texto literal"
    limpo("confirmação de exclusão")
    assert app.violacoes_csp() == []


# ----------------------------------------------------------------------------
# Funcionamento
# ----------------------------------------------------------------------------
def test_as_tres_tarefas_do_roteiro(abrir):
    app = abrir()
    assert "Quanto tempo" in app.texto()
    app.tocar('label[for="t15"]')
    assert "Revisar normalização" in app.texto()  # tarefa 1: sugestão de 15 minutos
    app.tocar("#btn-done", espera=600)
    assert "5 de 12" in app.texto()  # tarefa 2: semana na Tela de Progresso
    app.cadastrar_bloco("Banco de Dados", "Revisar modelo relacional")
    assert "Revisar modelo relacional" in app.texto()  # tarefa 3: bloco salvo


def test_botoes_ficam_desativados_quando_nao_fazem_sentido(abrir):
    app = abrir()
    assert app.pagina.locator("#btn-done").count() == 0  # sem tempo escolhido, ainda não há o que concluir
    desativados = app.pagina.locator("#app button[disabled]")
    assert desativados.count() == 2  # "Concluir bloco" e "Trocar sugestão"
    app.tocar('label[for="t15"]')
    assert app.pagina.locator("#btn-done").is_enabled()


# ----------------------------------------------------------------------------
# Acessibilidade
# ----------------------------------------------------------------------------
@pytest.mark.parametrize("estado", ["T1.1", "T1.2", "T1.3", "T2.1", "T2.2", "T2.3", "T3.1", "T3.2"])
def test_alvos_de_toque_de_pelo_menos_44px(abrir, estado):
    app = abrir()
    app.ir_para(estado)
    controles = app.pagina.evaluate(CONTROLES_VISIVEIS)
    assert controles, "nenhum controle encontrado"
    pequenos = [c for c in controles if c["largura"] < 44 or c["altura"] < 44]
    assert pequenos == [], f"menores que 44x44 em {estado}: {pequenos}"


def _luminancia(hexa):
    r, g, b = (int(hexa[i:i + 2], 16) / 255 for i in (1, 3, 5))
    lin = lambda c: c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4
    return 0.2126 * lin(r) + 0.7152 * lin(g) + 0.0722 * lin(b)


def _contraste(a, b):
    la, lb = sorted((_luminancia(a), _luminancia(b)), reverse=True)
    return (la + 0.05) / (lb + 0.05)


# Os mesmos números que aparecem no README.
PARES = [
    ("Tinta sobre fundo", "#15233B", "#F2F5FA", "14.4"),
    ("Texto de apoio sobre fundo", "#566680", "#F2F5FA", "5.3"),
    ("Branco sobre verde", "#FFFFFF", "#17784A", "5.5"),
    ("Branco sobre azul", "#FFFFFF", "#2457C5", "6.5"),
    ("Branco sobre laranja", "#FFFFFF", "#B5510B", "5.1"),
    ("Vermelho de erro sobre fundo", "#B42318", "#F2F5FA", "6.0"),
]


@pytest.mark.parametrize("nome,texto,fundo,publicado", PARES)
def test_contraste_minimo_aa_da_paleta(nome, texto, fundo, publicado):
    razao = _contraste(texto, fundo)
    assert razao >= 4.5, f"{nome}: {razao:.2f} (mínimo 4,5)"
    assert f"{razao:.1f}" == publicado, f"{nome}: o README diz {publicado}, o cálculo dá {razao:.2f}"
    html = _html().lower()
    for cor in (texto, fundo):
        if cor != "#FFFFFF":
            assert cor.lower() in html, f"{cor} não está no index.html"


def test_duracao_sempre_com_icone_e_texto(abrir):
    app = abrir()
    for minutos in (5, 15, 30):
        rotulo = app.pagina.locator(f'label[for="t{minutos}"]')
        assert rotulo.locator("svg").count() == 1, f"{minutos} min sem ícone"
        assert re.search(rf"\b{minutos}\s*min", rotulo.inner_text()), f"{minutos} min sem texto"


def test_teclado_mostra_onde_esta_o_foco(abrir):
    app = abrir()
    sem_indicador = []
    for _ in range(12):
        app.pagina.keyboard.press("Tab")
        info = app.pagina.evaluate(
            """() => {
                const a = document.activeElement;
                if (a === document.body) return null;
                const ve = (e) => { const c = getComputedStyle(e); return c.outlineStyle !== 'none' && parseFloat(c.outlineWidth) >= 2; };
                const rotulo = a.labels && a.labels[0];
                return { nome: (a.innerText || a.id || a.tagName).slice(0, 24), visivel: ve(a) || (rotulo ? ve(rotulo) : false) };
            }"""
        )
        if info is None:
            break  # a ordem de Tab terminou
        if not info["visivel"]:
            sem_indicador.append(info["nome"])
    assert sem_indicador == []


def test_animacao_de_abertura_respeita_reduzir_movimento(abrir):
    app = abrir(reduced_motion="reduce", esperar_abertura=False)
    nomes = app.pagina.evaluate(
        "[...document.querySelectorAll('#splash, #splash *')].map((e) => getComputedStyle(e).animationName)"
    )
    assert nomes and all(n == "none" for n in nomes)


@pytest.mark.parametrize("largura", [320, 360, 390, 414])
def test_cabe_na_tela_sem_rolagem_horizontal(abrir, largura):
    app = abrir(largura=largura, altura=844)
    assert app.pagina.evaluate("document.documentElement.scrollWidth") <= largura
    cortes = app.pagina.evaluate(
        "[...document.querySelectorAll('.chip label')].filter((l) => l.scrollWidth > l.clientWidth).length"
    )
    assert cortes == 0
