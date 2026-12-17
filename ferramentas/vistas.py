"""Gera /crm/, /agencia/ e /ia/ como páginas estáticas a partir do index.html.

Antes, essas três rotas eram o index.html por rewrite, e o título, a descrição e o
canonical só trocavam por JavaScript. O Google lia o HTML com canonical "/" e podia
tratar /crm/ como cópia da página inicial. Aqui cada vista sai com o próprio <head>.

Rode sempre que mudar o index.html:
    python3 ferramentas/vistas.py
"""
import html, pathlib, re

RAIZ = pathlib.Path(__file__).resolve().parent.parent
BASE = "https://www.gruposax.com.br"
src = (RAIZ / "index.html").read_text(encoding="utf-8")


def vista(chave):
    m = re.search(r"\b" + chave + r":\{rot:'[^']*',path:'([^']*)',titulo:'([^']*)',desc:'([^']*)'", src)
    if not m:
        raise SystemExit(f"vista {chave} não encontrada no index.html")
    return m.group(1), m.group(2), m.group(3)


def trocar(h, padrao, novo):
    h2, n = re.subn(padrao, lambda _: novo, h, count=1)
    if n != 1:
        raise SystemExit(f"não achei: {padrao}")
    return h2


for chave in ("crm", "agencia", "ia"):
    caminho, titulo, desc = vista(chave)
    t, d, url = html.escape(titulo), html.escape(desc), BASE + caminho
    h = src
    h = trocar(h, r'<html lang="pt-BR" data-vista="[^"]*">', f'<html lang="pt-BR" data-vista="{chave}">')
    h = trocar(h, r"<title>[^<]*</title>", f"<title>{t}</title>")
    h = trocar(h, r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{d}">')
    h = trocar(h, r'<meta property="og:title" content="[^"]*">', f'<meta property="og:title" content="{t}">')
    h = trocar(h, r'<meta property="og:description" content="[^"]*">', f'<meta property="og:description" content="{d}">')
    h = trocar(h, r'<link rel="canonical" href="[^"]*">', f'<link rel="canonical" href="{url}"><meta property="og:url" content="{url}">')
    h = h.replace("<!doctype html>", "<!doctype html>\n<!-- Gerado por ferramentas/vistas.py a partir do index.html. Não edite aqui. -->", 1)
    destino = RAIZ / caminho.strip("/") / "index.html"
    destino.parent.mkdir(exist_ok=True)
    destino.write_text(h, encoding="utf-8")
    print(f"{caminho} -> {titulo}")
