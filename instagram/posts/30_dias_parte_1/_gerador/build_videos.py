# -*- coding: utf-8 -*-
"""Gera os 10 vídeos de anúncio (Reels/Stories 9:16, 1080x1920, 30 fps, ~15 s) + textos dos anúncios.

Uso: python3 build_videos.py <dir_products> <saida> [n ...]
Requer: pillow, numpy, ffmpeg e as fontes em ./fonts.
Estrutura: gancho (1,8 s) -> 4 produtos com a frase (2,7 s cada) -> CTA (3 s).
Áreas seguras do Reels respeitadas: nada importante nos 220 px de cima nem nos 380 px de baixo.
"""
import math
import os
import re
import subprocess
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

from posts30 import MOSTRAR_PRECO, VIDEOS

PROD, OUT = sys.argv[1:3]
ONLY = sys.argv[3:]
HERE = os.path.dirname(os.path.abspath(__file__))
W, H, FPS = 1080, 1920, 30
T_HOOK, T_SCENE, T_CTA, T_TR = 1.8, 2.7, 3.2, 0.32
BG = (15, 15, 16)
LIME = (215, 255, 62)
ORANGE = (245, 168, 59)  # a parte engraçada; lima fica para botão, selo e logo
INK = (18, 18, 18)
WHITE = (244, 244, 245)
MUTE = (161, 161, 170)


def font(name, size):
    return ImageFont.truetype(os.path.join(HERE, "fonts", name), size)


def ease(t):  # easeOutCubic
    t = max(0.0, min(1.0, t))
    return 1 - (1 - t) ** 3


def back(t):  # easeOutBack
    t = max(0.0, min(1.0, t))
    c1, c3 = 1.70158, 2.70158
    return 1 + c3 * (t - 1) ** 3 + c1 * (t - 1) ** 2


# ------------------------------------------------------------------ texto com <em> (laranja)
def parse(text):
    lines = []
    em = False
    for raw in text.split("<br>"):
        segs = []
        for part in re.split(r"(</?em>)", raw):
            if part == "<em>":
                em = True
            elif part == "</em>":
                em = False
            elif part:
                segs.append((part, em))
        lines.append(segs)
    return lines


def text_block(text, fname, maxw, size, color=WHITE, accent=ORANGE, lh=1.04, align="center", maxsize=None):
    """Renderiza o texto em RGBA, reduzindo a fonte até caber em maxw."""
    lines = parse(text)
    while True:
        f = font(fname, size)
        widths = [sum(f.getlength(s) for s, _ in ln) for ln in lines]
        if max(widths) <= maxw or size <= 20:
            break
        size -= 2
    asc, desc = f.getmetrics()
    lhpx = int(size * lh)
    img = Image.new("RGBA", (maxw, lhpx * len(lines) + desc + 8), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    for i, ln in enumerate(lines):
        x = (maxw - widths[i]) / 2 if align == "center" else 0
        for s, em in ln:
            d.text((x, i * lhpx), s, font=f, fill=accent if em else color)
            x += f.getlength(s)
    return img


def rounded(size, r, fill):
    im = Image.new("RGBA", size, (0, 0, 0, 0))
    ImageDraw.Draw(im).rounded_rectangle((0, 0, size[0] - 1, size[1] - 1), r, fill=fill)
    return im


def pill(text, fname, size, fg, bg, padx=28, pady=18, arrow=False):
    f = font(fname, size)
    tw = int(f.getlength(text))
    # Seta desenhada (as fontes da marca nao tem o caractere "→" e mostrariam um quadrado)
    aw = int(size * 0.95) if arrow else 0
    gap = int(size * 0.45) if arrow else 0
    w = tw + gap + aw + 2 * padx
    asc, desc = f.getmetrics()
    h = asc + desc + 2 * pady - 6
    im = rounded((w, h), h // 2, bg)
    d = ImageDraw.Draw(im)
    d.text((padx, pady - 4), text, font=f, fill=fg)
    if arrow:
        x0 = padx + tw + gap
        cap = f.getbbox("A")
        cy = pady - 4 + (cap[1] + cap[3]) / 2
        th = max(4, int(size * 0.14))
        head = size * 0.42
        d.rectangle((x0, cy - th / 2, x0 + aw - head * 0.6, cy + th / 2), fill=fg)
        d.polygon([(x0 + aw - head, cy - head * 0.85), (x0 + aw, cy), (x0 + aw - head, cy + head * 0.85)], fill=fg)
    return im


def logo():
    im = Image.new("RGBA", (420, 70), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.text((0, 0), "Roupa de Domingo", font=font("archivo-800.ttf", 40), fill=WHITE)
    d.text((2, 50), "ESTAMPAS SEM ANESTESIA", font=font("space-grotesk-700.ttf", 15), fill=LIME)
    return im


LOGO = logo()


def paste(base, im, x, y, alpha=1.0):
    if alpha <= 0:
        return
    if alpha < 1:
        im = im.copy()
        im.putalpha(im.getchannel("A").point(lambda a: int(a * alpha)))
    base.alpha_composite(im, (int(x), int(y)))


def radial_bg():
    y, x = np.mgrid[0:H, 0:W]
    d = np.sqrt(((x - W * 0.85) / 900) ** 2 + ((y + 150) / 800) ** 2)
    g = np.clip(1 - d, 0, 1)[..., None] * 0.18
    arr = (np.array(BG) * (1 - g) + np.array(LIME) * g).astype(np.uint8)
    return Image.fromarray(arr, "RGB").convert("RGBA")


BGIMG = radial_bg()

PRECO = {"camiseta": "R$ 99,90", "oversized": "R$ 99,90", "moletom": "R$ 134,90", "caneca": "R$ 64,90"}
ESPECIAL = {"camiseta-voto-e-secreto-opiniao-nao": "R$ 89,90", "camiseta-kkkkkkkkk-chorei": "R$ 89,90",
            "camiseta-voce-nao-devia-estar-aqui": "R$ 119,90", "moletom-socialmente-indisponivel": "R$ 219,90",
            "caneca-aceita-que-doi-menos": "R$ 69,90", "moletom-gola-careca": "R$ 134,90"}


def preco(img):
    for k, v in ESPECIAL.items():
        if img.startswith(k):
            return v
    return PRECO[img.split("-")[0]]


# ------------------------------------------------------------------ cenas
class Scene:
    """Produto ocupando quase toda a tela, frase em cima, etiqueta com preço embaixo."""

    def __init__(self, c):
        src = Image.open(os.path.join(PROD, c["img"])).convert("RGB")
        kind = c["img"].split("-")[0]
        self.zoom0 = {"caneca": 1.05}.get(kind, 1.0)
        self.cy, self.base = {"camiseta": (1090, 1650), "oversized": (1065, 1170), "moletom": (1120, 1300)}.get(kind, (1010, 1480))
        self.src = src.resize((1700, 1700), Image.LANCZOS)
        a = np.asarray(src)
        corners = np.concatenate([a[:40, :40].reshape(-1, 3), a[:40, -40:].reshape(-1, 3), a[-40:, :40].reshape(-1, 3), a[-40:, -40:].reshape(-1, 3)])
        self.bgc = tuple(int(x) for x in np.median(corners, axis=0)) + (255,)
        self.phrase = text_block(re.sub(r"</?(BR|EM)>", lambda m: m.group(0).lower(), c["frase"].upper()), "archivo-900.ttf", 940, 84, lh=1.02)
        self.tag = pill(c["tag"].upper(), "space-grotesk-700.ttf", 30, WHITE, (15, 15, 16, 240))
        self.price = pill("A PARTIR DE " + preco(c["img"]), "archivo-800.ttf", 36, INK, LIME + (255,)) if MOSTRAR_PRECO else None
        self.url = pill("roupadedomingo.com.br", "space-grotesk-700.ttf", 28, INK, (255, 255, 255, 235))

    def frame(self, t, dur):
        fr = Image.new("RGBA", (W, H), self.bgc)
        # produto (Ken Burns): ocupa a largura toda, centralizado na área útil
        s = self.zoom0 * (1.0 + 0.07 * (t / dur))
        side = int(self.base * s)
        p = self.src.resize((side, side), Image.BILINEAR)
        fr.paste(p, ((W - side) // 2, self.cy - side // 2))
        # faixa da frase
        ph = self.phrase
        box_h = ph.height + 70
        a = ease((t - 0.12) / 0.35)
        box = rounded((1000, box_h), 34, (15, 15, 16, 238))
        yb = 230 - (1 - a) * 60
        paste(fr, box, 40, yb, a)
        paste(fr, ph, 70, yb + 38, a)
        # etiqueta
        b = back((t - 0.35) / 0.4)
        if b > 0:
            if self.price is None:
                row = self.tag
            else:
                row = Image.new("RGBA", (self.tag.width + self.price.width + 14, max(self.tag.height, self.price.height)), (0, 0, 0, 0))
                row.alpha_composite(self.tag, (0, (row.height - self.tag.height) // 2))
                row.alpha_composite(self.price, (self.tag.width + 14, (row.height - self.price.height) // 2))
            sc = max(0.01, b)
            row2 = row.resize((max(1, int(row.width * sc)), max(1, int(row.height * sc))), Image.BILINEAR)
            paste(fr, row2, (W - row2.width) / 2, 1480 + (row.height - row2.height) / 2)
        paste(fr, self.url, (W - self.url.width) / 2, 1480 + 100, ease((t - 0.5) / 0.3))
        return fr


class Hook:
    def __init__(self, v, first_img):
        self.lines = [text_block(l, "archivo-800.ttf", 960, 120, lh=1.05) for l in v["gancho"].split("<br>")]
        # cada linha mantém o estado do <em> da anterior
        lines = parse(v["gancho"])
        self.lines = []
        for ln in lines:
            txt = "".join(f"<em>{s}</em>" if em else s for s, em in ln)
            self.lines.append(text_block(txt, "archivo-800.ttf", 960, 116, lh=1.05))
        self.badge = pill("NOVA COLEÇÃO DE INDIRETAS" if not v.get("risco") else "AVISO: HUMOR ÁCIDO", "space-grotesk-700.ttf", 28, INK, LIME + (255,))
        im = Image.open(os.path.join(PROD, first_img)).convert("RGB").resize((760, 760), Image.LANCZOS)
        self.peek = rounded((760, 760), 40, (255, 255, 255, 255))
        mask = self.peek.getchannel("A")
        im = im.convert("RGBA")
        im.putalpha(mask)
        self.peek = im

    def frame(self, t, dur):
        fr = BGIMG.copy()
        paste(fr, LOGO, 60, 250, ease(t / 0.3))
        paste(fr, self.badge, 60, 370, ease((t - 0.1) / 0.3))
        y = 470
        for i, ln in enumerate(self.lines):
            a = ease((t - 0.15 - i * 0.18) / 0.35)
            paste(fr, ln, 60, y + (1 - a) * 70, a)
            y += ln.height
        a = ease((t - 0.6) / 0.6)
        paste(fr, self.peek.rotate(-4 * a, resample=Image.BICUBIC, expand=True), 160, 1950 - 650 * a, 1)
        return fr


class Cta:
    def __init__(self, v):
        self.title = text_block(v["cta"], "archivo-800.ttf", 960, 112, lh=1.05)
        thumbs = []
        for c in v["cenas"]:
            im = Image.open(os.path.join(PROD, c["img"])).convert("RGB").resize((450, 450), Image.LANCZOS).convert("RGBA")
            im.putalpha(rounded((450, 450), 30, (255, 255, 255, 255)).getchannel("A"))
            thumbs.append(im)
        self.thumbs = thumbs
        self.btn = pill("COMPRAR AGORA", "archivo-900.ttf", 52, INK, LIME + (255,), padx=56, pady=34, arrow=True)
        self.url = text_block("roupadedomingo<em>.com.br</em>", "space-grotesk-700.ttf", 960, 40)
        self.sub = text_block("Camisetas • Moletons • Canecas", "space-grotesk-500.ttf", 960, 32, color=MUTE)
        # Layout pelo tamanho do titulo: as fotos encolhem para o botao, o site e a linha de baixo
        # ficarem abaixo delas, no fundo escuro, ate y=1760
        self.y0 = 380 + self.title.height + 40
        rows = (len(self.thumbs) + 1) // 2
        below = 40 + self.btn.height + 30 + self.url.height + 18 + self.sub.height
        self.ts = int(min(450, (1760 - self.y0 - below - (rows - 1) * 30) / rows))
        self.gridh = rows * self.ts + (rows - 1) * 30
        self.thumbs = [th.resize((self.ts, self.ts), Image.LANCZOS) for th in self.thumbs]

    def frame(self, t, dur):
        fr = BGIMG.copy()
        paste(fr, LOGO, (W - LOGO.width) / 2 + 10, 240, ease(t / 0.3))
        a = ease((t - 0.1) / 0.4)
        paste(fr, self.title, 60, 360 + (1 - a) * 60, a)
        y0, ts = self.y0, self.ts
        for i, th in enumerate(self.thumbs):
            b = back((t - 0.25 - i * 0.1) / 0.4)
            if b <= 0:
                continue
            sc = max(0.01, b)
            im = th.resize((max(1, int(ts * sc)), max(1, int(ts * sc))), Image.BILINEAR)
            cx = W / 2 + (-(ts + 30) / 2 if i % 2 == 0 else (ts + 30) / 2)
            cy = y0 + ts / 2 + (i // 2) * (ts + 30)
            paste(fr, im, cx - im.width / 2, cy - im.height / 2)
        pulse = 1 + 0.045 * math.sin(max(0, t - 0.9) * 2 * math.pi * 1.4) * (t > 0.9)
        b = back((t - 0.8) / 0.4)
        if b > 0:
            sc = max(0.01, b * pulse)
            im = self.btn.resize((max(1, int(self.btn.width * sc)), max(1, int(self.btn.height * sc))), Image.BILINEAR)
        yb = y0 + self.gridh + 40
        if b > 0:
            paste(fr, im, (W - im.width) / 2, yb + (self.btn.height - im.height) / 2)
        yu = yb + self.btn.height + 30
        paste(fr, self.url, 60, yu, ease((t - 1.0) / 0.4))
        paste(fr, self.sub, 60, yu + self.url.height + 18, ease((t - 1.1) / 0.4))
        return fr


def render(v):
    segs = [(Hook(v, v["cenas"][0]["img"]), T_HOOK)] + [(Scene(c), T_SCENE) for c in v["cenas"]] + [(Cta(v), T_CTA)]
    total = sum(d for _, d in segs)
    nf = int(round(total * FPS))
    name = f"video-{v['n']:02d}_{v['slug']}" + ("_RISCO-DE-REPROVACAO" if v.get("risco") else "")
    os.makedirs(OUT, exist_ok=True)
    path = os.path.join(OUT, name + ".mp4")
    cmd = ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
           "-i", "-", "-f", "lavfi", "-i", "anullsrc=r=44100:cl=stereo", "-shortest",
           "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p", "-profile:v", "high",
           "-c:a", "aac", "-b:a", "128k", "-movflags", "+faststart", path]
    ff = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    starts = []
    acc = 0
    for s, d in segs:
        starts.append(acc)
        acc += d
    thumb = None
    for f in range(nf):
        t = f / FPS
        k = max(i for i, st in enumerate(starts) if st <= t + 1e-9)
        seg, d = segs[k]
        lt = t - starts[k]
        cur = seg.frame(lt, d)
        if k > 0 and lt < T_TR:  # transição: a cena nova empurra a anterior
            pseg, pd = segs[k - 1]
            prev = pseg.frame(pd, pd)
            e = ease(lt / T_TR)
            fr = Image.new("RGBA", (W, H), (0, 0, 0, 255))
            fr.alpha_composite(prev, (int(-W * e), 0))
            fr.alpha_composite(cur, (int(W * (1 - e)), 0))
            cur = fr
        rgb = cur.convert("RGB")
        if thumb is None and k == 1 and lt > 1.2:
            thumb = rgb
        ff.stdin.write(rgb.tobytes())
    ff.stdin.close()
    ff.wait()
    if thumb:
        thumb.save(os.path.join(OUT, name + "_capa.jpg"), quality=90)
    return name, total


def ads_txt(results):
    L = ["VÍDEOS PARA ANÚNCIO PAGO - INSTAGRAM / FACEBOOK (Meta Ads)",
         "Formato: 9:16, 1080x1920, 30 fps, ~16 s, H.264 + faixa de áudio muda (adicione uma música da biblioteca do Instagram/Meta).",
         "Serve para Reels, Stories e feed (a Meta recorta 4:5 no feed; a parte importante fica no centro).",
         "Áreas seguras respeitadas: textos e preço longe dos 220 px de cima e dos 380 px de baixo.",
         "Os vídeos marcados RISCO-DE-REPROVACAO têm palavrão, piada de aparência/doença ou humor político:",
         "a política de anúncios da Meta pode reprovar ou limitar a entrega. Use como teste, com orçamento baixo.",
         "Sugestão de público: 18-40 anos, Brasil, interesses em humor, memes, stand-up e camisetas.",
         "Botão: Comprar agora -> https://roupadedomingo.com.br (use UTM, ex.: ?utm_source=meta&utm_medium=paid&utm_campaign=<slug>)", ""]
    sep = "=" * 72
    for v, (name, total) in results:
        L += [sep, f"VÍDEO {v['n']:02d}: {name}.mp4  ({total:.1f} s)" + ("  ⚠️ RISCO DE REPROVAÇÃO" if v.get("risco") else ""),
              sep,
              "Produtos: " + " | ".join(f"{c['tag']} {re.sub('<br>', ' ', c['frase'])}" for c in v["cenas"]),
              f"Título do anúncio: {v['titulo']}",
              f"Botão: {v['botao']}",
              f"Link: https://roupadedomingo.com.br/?utm_source=meta&utm_medium=paid&utm_campaign={v['slug']}",
              "", "Texto principal:", v["texto"], "", ""]
    open(os.path.join(OUT, "textos-dos-anuncios.txt"), "w", encoding="utf-8").write("\n".join(L))


if __name__ == "__main__":
    res = []
    for v in VIDEOS:
        if ONLY and str(v["n"]) not in ONLY:
            continue
        r = render(v)
        print("ok", r)
        res.append((v, r))
    if not ONLY:
        ads_txt(res)
