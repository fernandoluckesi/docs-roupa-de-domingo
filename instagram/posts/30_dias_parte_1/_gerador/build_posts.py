# -*- coding: utf-8 -*-
"""Gera as pastas dos 30 dias (PNGs 1080x1350 + legenda.txt).

Uso: python3 build_posts.py <dir_products> <dir_print_arts> <saida>
Requer: pillow, playwright (chromium) e as fontes em ./fonts (Archivo e Space Grotesk).
"""
import datetime as dt
import html as H
import os
import sys

from PIL import Image, ImageOps
from playwright.sync_api import sync_playwright

from posts30 import ANUNCIOS, POSTS

# SET=anuncios gera os posts avulsos de trafego pago (ANUNCIOS) em vez do calendario
LISTA = ANUNCIOS if os.environ.get("SET") == "anuncios" else POSTS

PROD, ARTS, OUT = sys.argv[1:4]
HERE = os.path.dirname(os.path.abspath(__file__))
TMP = os.path.join(HERE, ".tmp")
os.makedirs(TMP, exist_ok=True)
W, HH = 1080, 1350
DIAS = ["segunda", "terça", "quarta", "quinta", "sexta", "sábado", "domingo"]


def furl(p):
    return "file://" + os.path.abspath(p)


def ff(name):
    return furl(os.path.join(HERE, "fonts", name))


CSS = f"""
@font-face{{font-family:Archivo;font-weight:600;src:url({ff('archivo-600.ttf')})}}
@font-face{{font-family:Archivo;font-weight:800;src:url({ff('archivo-800.ttf')})}}
@font-face{{font-family:Archivo;font-weight:900;src:url({ff('archivo-900.ttf')})}}
@font-face{{font-family:Grotesk;font-weight:400;src:url({ff('space-grotesk-400.ttf')})}}
@font-face{{font-family:Grotesk;font-weight:500;src:url({ff('space-grotesk-500.ttf')})}}
@font-face{{font-family:Grotesk;font-weight:700;src:url({ff('space-grotesk-700.ttf')})}}
:root{{--bg:#0f0f10;--surf:#1e1e22;--line:#2e2e36;--txt:#f4f4f5;--mute:#a1a1aa;--lime:#d7ff3e;--orange:#f5a83b;--ink:#121212}}
*{{box-sizing:border-box;margin:0;padding:0}}
html,body{{width:{W}px;height:{HH}px;overflow:hidden}}
body{{font-family:Grotesk,sans-serif;color:var(--txt);position:relative;background:var(--bg)}}
em{{font-style:normal;color:var(--orange)}}
.chip{{position:absolute;left:56px;top:52px;background:var(--lime);color:var(--ink);font:700 22px/1 Grotesk;
  letter-spacing:.08em;padding:13px 20px;border-radius:999px;text-transform:uppercase;box-shadow:0 6px 20px rgba(0,0,0,.18);max-width:640px}}
.logo{{position:absolute;right:56px;top:44px;background:rgba(15,15,16,.92);border-radius:16px;padding:12px 18px;text-align:right;line-height:1}}
.logo b{{font:800 26px/1 Archivo;display:block;letter-spacing:-.01em;color:#fff}}
.logo i{{font:700 11px/1 Grotesk;letter-spacing:.18em;color:var(--lime);font-style:normal;text-transform:uppercase}}
.tag{{position:absolute;left:56px;bottom:52px;display:flex;align-items:stretch;border-radius:18px;overflow:hidden;
  box-shadow:0 10px 30px rgba(0,0,0,.25)}}
.tag span{{background:rgba(15,15,16,.94);color:#fff;font:700 22px/1 Grotesk;letter-spacing:.1em;text-transform:uppercase;padding:20px 22px;display:flex;align-items:center}}
.tag b{{background:var(--lime);color:var(--ink);font:800 34px/1 Archivo;padding:14px 20px;display:flex;flex-direction:column;justify-content:center}}
.tag b small{{font:700 12px/1 Grotesk;letter-spacing:.14em;margin-bottom:5px}}
.url{{position:absolute;right:56px;bottom:62px;font:700 22px/1 Grotesk;color:var(--ink);background:rgba(255,255,255,.9);padding:12px 16px;border-radius:12px}}
.url em{{color:#a84a00}}
.swipe{{position:absolute;right:56px;top:50%;transform:translateY(-50%);background:rgba(15,15,16,.9);color:var(--lime);
  font:800 40px/1 Archivo;width:76px;height:76px;border-radius:50%;display:flex;align-items:center;justify-content:center}}
.card{{background:#fff;border-radius:26px;overflow:hidden}}
.card img{{width:100%;height:100%;object-fit:cover;display:block}}
"""

LOGO = '<div class="logo"><b>Roupa de Domingo</b><i>estampas sem anestesia</i></div>'


def crop_photo(img, zoom=None, fy=None):
    """Recorta a foto 2000x2000 em 4:5 com o produto ocupando quase todo o quadro."""
    src = Image.open(os.path.join(PROD, img)).convert("RGB")
    kind = img.split("-")[0]
    if kind == "oversized":
        # Peça inteira, mangas incluídas: completa o fundo branco em cima e embaixo até dar 4:5
        m = int(src.width * .035)
        src = src.crop((m, 0, src.width - m, src.height))
        out = ImageOps.pad(src, (W, HH), Image.LANCZOS, color=src.getpixel((2, 2)), centering=(.5, .5))
        p = os.path.join(TMP, f"crop_{img.rsplit('.', 1)[0]}.jpg")
        out.save(p, quality=95)
        return p
    S = src.width
    dz = {"camiseta": (1.0, .5), "moletom": (1.0, .5),
          "caneca": (1.0, .5)}[kind]
    zoom = zoom or dz[0]
    fy = fy if fy is not None else dz[1]
    h = S / zoom
    w = h * W / HH
    cx, cy = S / 2, fy * S
    top = min(max(cy - h / 2, 0), S - h)
    left = min(max(cx - w / 2, 0), S - w)
    out = src.crop((int(left), int(top), int(left + w), int(top + h))).resize((W, HH), Image.LANCZOS)
    p = os.path.join(TMP, f"crop_{img.rsplit('.', 1)[0]}_{zoom}_{fy}.jpg")
    out.save(p, quality=95)
    return p


def trim_art(cat, key, tom):
    p = os.path.join(ARTS, cat, f"{key}--para-peca-{tom}.png")
    im = Image.open(p).convert("RGBA")
    bb = im.getchannel("A").getbbox()
    im = im.crop(bb)
    o = os.path.join(TMP, f"art_{key}_{tom}.png")
    im.save(o)
    return o, im.size


def s_foto(s, p, i, n):
    label = s.get("label") or (p["chip"] if i == 0 else None)
    chip = f'<div class="chip">{label}</div>' if label else ""
    swipe = '<div class="swipe">→</div>' if (i == 0 and n > 1) else ""
    preco = f'<b><small>A PARTIR DE</small>{s["preco"]}</b>' if s.get("preco") else ""
    return f"""<img src="{furl(crop_photo(s['img'], s.get('zoom'), s.get('fy')))}" style="position:absolute;inset:0;width:100%;height:100%">
{chip}{LOGO}{swipe}
<div class="tag"><span>{s['tag']}</span>{preco}</div>
<div class="url">roupadedomingo<em>.com.br</em></div>"""


FOLD = os.environ.get("FOLD", os.path.join(HERE, "dobradas"))


def s_dobrada(s, p, i, n):
    label = s.get("label") or (p["chip"] if i == 0 else None)
    chip = f'<div class="chip">{label}</div>' if label else ""
    swipe = '<div class="swipe">→</div>' if (i == 0 and n > 1) else ""
    preco = f'<b><small>A PARTIR DE</small>{s["preco"]}</b>' if s.get("preco") else ""
    return f"""<img src="{furl(os.path.join(FOLD, s['img']))}" style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover">
{chip}{LOGO}{swipe}
<div class="tag"><span>{s['tag']}</span>{preco}</div>"""


def s_arte(s, p, i, n):
    path, (aw, ah) = trim_art(s["cat"], s["key"], s["tom"])
    dark = s["tom"] == "escura"
    bg = "#111113" if dark else "#f4f4f5"
    fg = "#f4f4f5" if dark else "#121212"
    maxw, maxh = 900, 900
    k = min(maxw / aw, maxh / ah)
    w, h = int(aw * k), int(ah * k)
    return f"""<div style="position:absolute;inset:0;background:{bg}"></div>
<div class="chip">A estampa, de perto</div>{LOGO}
<img src="{furl(path)}" style="position:absolute;left:{(W-w)//2}px;top:{200 + (950-h)//2}px;width:{w}px;height:{h}px">
<div style="position:absolute;left:56px;right:56px;bottom:56px;display:flex;justify-content:space-between;align-items:center;
font:500 24px/1.3 Grotesk;color:{fg};opacity:.8"><span>Arte original da loja, a mesma impressa na peça.</span><span style="font-weight:700">roupadedomingo.com.br</span></div>"""


def s_cta(s, p, i, n):
    a, b = s["imgs"]
    return f"""<div style="position:absolute;inset:0;background:radial-gradient(900px 700px at 85% -10%,rgba(215,255,62,.16),transparent 60%),#0f0f10"></div>
<div class="chip">{p['chip']}</div>{LOGO}
<div style="position:absolute;left:56px;right:56px;top:170px;font:800 84px/1.0 Archivo;letter-spacing:-.03em">{s['titulo']}</div>
<div class="card" style="position:absolute;left:70px;top:480px;width:450px;height:560px;transform:rotate(-3deg)"><img src="{furl(crop_photo(a))}"></div>
<div class="card" style="position:absolute;right:70px;top:450px;width:450px;height:560px;transform:rotate(3deg)"><img src="{furl(crop_photo(b))}"></div>
<div style="position:absolute;left:56px;right:56px;bottom:56px;display:flex;align-items:center;justify-content:space-between;gap:30px">
<div style="font:500 24px/1.3 Grotesk;color:var(--mute);max-width:520px">{s['sub']}</div>
<div style="background:var(--lime);color:var(--ink);font:800 32px/1 Archivo;padding:26px 30px;border-radius:999px;white-space:nowrap">Comprar no link da bio →</div></div>"""


def s_capa(s, p, i, n):
    cells = "".join(f'<div class="card"><img src="{furl(crop_photo(x))}"></div>' for x in s["imgs"])
    return f"""<div style="position:absolute;inset:0;background:radial-gradient(900px 700px at 85% -10%,rgba(215,255,62,.16),transparent 60%),#0f0f10"></div>
<div class="chip">{p['chip']}</div>{LOGO}
<div style="position:absolute;left:56px;right:56px;top:160px;font:800 76px/1.0 Archivo;letter-spacing:-.03em">{s['titulo']}</div>
<div style="position:absolute;left:56px;right:56px;top:350px;font:500 30px/1.3 Grotesk;color:var(--mute)">{s['sub']}</div>
<div style="position:absolute;left:56px;right:56px;top:430px;bottom:130px;display:grid;grid-template-columns:1fr 1fr;grid-template-rows:1fr 1fr;gap:16px">{cells}</div>
<div style="position:absolute;left:56px;right:56px;bottom:50px;display:flex;justify-content:space-between;align-items:center">
<span style="font:700 26px/1 Grotesk">roupadedomingo<em>.com.br</em></span>
<span style="background:var(--lime);color:var(--ink);font:800 28px/1 Archivo;padding:16px 24px;border-radius:999px">Arrasta →</span></div>"""


T = dict(dobrada=s_dobrada, foto=s_foto, arte=s_arte, cta=s_cta, capa=s_capa)


def pasta(p):
    if p.get("pasta"):
        return p["pasta"]
    return f"dia-{p['dia']:02d}_{p['data']}_{p['slug']}"


def legenda_txt(p):
    d = dt.date.fromisoformat(p["data"])
    n = len(p["slides"])
    desc = {"dobrada": "camiseta dobrada (foto realista)", "foto": "foto do produto", "arte": "arte da estampa em tela cheia", "cta": "fechamento com CTA",
            "capa": "capa do carrossel"}
    sl = "\n".join(f"  {k+1:02d}.png - {desc[s['t']]}" + (f" ({s['tag']}: {s['img'][:-4]})" if s['t'] in ('foto', 'dobrada') else "")
                   for k, s in enumerate(p["slides"]))
    sep = "=" * 72
    return f"""{sep}
{f"ANÚNCIO (impulsionar)" if p.get("pasta") else f"DIA {p['dia']:02d}/30"} | {d.strftime('%d/%m/%Y')} ({DIAS[d.weekday()]}) | sugestão de horário: {p.get('hora', '19h')}
FORMATO: {p['formato']}{f' ({n} imagens, postar na ordem)' if n > 1 else ''} | feed 4:5 (1080x1350)
TEMA: {H.unescape(p['chip']).capitalize()}
PRODUTO: {p['produto']}
{sep}

IMAGENS:
{sl}

LEGENDA (copiar a partir da linha abaixo):
------------------------------------------------------------------------
{p['legenda'].strip()}
"""


def main():
    only = sys.argv[4:]
    with sync_playwright() as pw:
        br = pw.chromium.launch(channel="chrome")
        pg = br.new_page(viewport={"width": W, "height": HH}, device_scale_factor=1)
        for p in LISTA:
            if only and p["slug"] not in only and str(p.get("dia")) not in only:
                continue
            d = os.path.join(OUT, pasta(p))
            os.makedirs(d, exist_ok=True)
            n = len(p["slides"])
            for i, s in enumerate(p["slides"]):
                body = T[s["t"]](s, p, i, n)
                doc = f'<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><style>{CSS}</style></head><body>{body}</body></html>'
                hp = os.path.join(TMP, "page.html")
                open(hp, "w", encoding="utf-8").write(doc)
                pg.goto(furl(hp))
                pg.wait_for_load_state("networkidle")
                pg.evaluate("document.fonts.ready")
                pg.screenshot(path=os.path.join(d, f"{i+1:02d}.png"))
            open(os.path.join(d, "legenda.txt"), "w", encoding="utf-8").write(legenda_txt(p))
            print("ok", pasta(p), n)
        br.close()


if __name__ == "__main__":
    main()
