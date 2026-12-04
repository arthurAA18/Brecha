#!/usr/bin/env python3
"""Mantém a Content-Security-Policy (CSP) do index.html em sincronia com o script embutido.

A CSP fica numa <meta http-equiv="Content-Security-Policy"> no <head>, porque o GitHub Pages
não permite configurar cabeçalhos HTTP. O script do protótipo só executa se o hash SHA-256
do texto dele estiver listado em `script-src`. Por isso, depois de editar o <script> do
index.html, é preciso recalcular o hash.

Uso:
    python tools/csp.py --check    # confere; sai com código 1 se estiver diferente
    python tools/csp.py --write    # recalcula os hashes e reescreve a <meta>
"""
import argparse
import base64
import hashlib
import re
import sys
from pathlib import Path

INDEX = Path(__file__).resolve().parents[1] / "index.html"

SCRIPT_RE = re.compile(r"<script(?![^>]*\ssrc\s*=)[^>]*>(.*?)</script>", re.S | re.I)
META_RE = re.compile(
    r'<meta\s+http-equiv="Content-Security-Policy"\s+content="([^"]*)"\s*>', re.I
)
ANCHOR = '<meta charset="utf-8">'

# Cada diretiva em uma linha para facilitar a leitura. O que não está listado fica bloqueado
# por `default-src 'none'`.
POLICY = [
    "default-src 'none'",
    "script-src {hashes}",
    "style-src 'unsafe-inline'",
    "font-src data:",
    "img-src data:",
    "connect-src 'none'",
    "media-src 'none'",
    "object-src 'none'",
    "frame-src 'none'",
    "worker-src 'none'",
    "manifest-src 'none'",
    "base-uri 'none'",
    "form-action 'none'",
]


def script_hashes(html: str) -> list[str]:
    """Hash de cada <script> embutido, do jeito que o navegador calcula.

    O analisador de HTML troca CRLF/CR por LF antes de montar o texto do script, então
    o hash precisa usar o mesmo texto normalizado.
    """
    hashes = []
    for body in SCRIPT_RE.findall(html):
        text = body.replace("\r\n", "\n").replace("\r", "\n")
        digest = hashlib.sha256(text.encode("utf-8")).digest()
        hashes.append("'sha256-" + base64.b64encode(digest).decode("ascii") + "'")
    return hashes


def expected_policy(html: str) -> str:
    hashes = script_hashes(html)
    if not hashes:
        raise SystemExit("Nenhum <script> embutido encontrado no index.html.")
    return "; ".join(POLICY).format(hashes=" ".join(hashes))


def current_policy(html: str):
    m = META_RE.search(html)
    return m.group(1) if m else None


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawTextHelpFormatter)
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--check", action="store_true", help="confere a CSP do index.html")
    g.add_argument("--write", action="store_true", help="recalcula e grava a CSP no index.html")
    args = ap.parse_args()

    raw = INDEX.read_bytes().decode("utf-8")
    want = expected_policy(raw)
    have = current_policy(raw)

    if args.check:
        if have == want:
            print("CSP em dia: o hash do script confere e a política não foi enfraquecida.")
            return 0
        print("CSP desatualizada ou alterada.", file=sys.stderr)
        print("  esperada:", want, file=sys.stderr)
        print("  atual:   ", have, file=sys.stderr)
        print("Rode: python tools/csp.py --write", file=sys.stderr)
        return 1

    tag = f'<meta http-equiv="Content-Security-Policy" content="{want}">'
    if have is None:
        if ANCHOR not in raw:
            raise SystemExit(f"Não achei {ANCHOR} para ancorar a CSP.")
        out = raw.replace(ANCHOR, ANCHOR + "\n" + tag, 1)
    else:
        out = META_RE.sub(lambda _m: tag, raw, count=1)
    if out == raw:
        print("Nada a fazer: a CSP já estava em dia.")
    else:
        INDEX.write_bytes(out.encode("utf-8"))
        print("CSP gravada no index.html.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
