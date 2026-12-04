"""Fixtures: servidor HTTP local (imita o GitHub Pages), navegador e fábrica de páginas."""
import functools
import http.server
import threading

import pytest
from playwright.sync_api import sync_playwright

from apoio import INDEX, RAIZ, App


class _Silencioso(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *args):
        pass


@pytest.fixture(scope="session")
def url_arquivo():
    return INDEX.as_uri()


@pytest.fixture(scope="session")
def url_http():
    tratador = functools.partial(_Silencioso, directory=str(RAIZ))
    servidor = http.server.ThreadingHTTPServer(("127.0.0.1", 0), tratador)
    threading.Thread(target=servidor.serve_forever, daemon=True).start()
    yield f"http://127.0.0.1:{servidor.server_address[1]}/index.html"
    servidor.shutdown()


@pytest.fixture(scope="session")
def navegador():
    with sync_playwright() as p:
        b = p.chromium.launch()
        yield b
        b.close()


@pytest.fixture
def abrir(navegador, url_arquivo):
    """abrir(url=None, largura=390, altura=844, esperar_abertura=True, **opcoes_do_contexto)"""
    contextos = []

    def _abrir(url=None, largura=390, altura=844, esperar_abertura=True, **opcoes):
        contexto = navegador.new_context(
            viewport={"width": largura, "height": altura},
            is_mobile=True,
            has_touch=True,
            **opcoes,
        )
        contextos.append(contexto)
        return App(contexto, url or url_arquivo, esperar_abertura=esperar_abertura)

    yield _abrir
    for c in contextos:
        c.close()
