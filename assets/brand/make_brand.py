# SPDX-License-Identifier: Apache-2.0
# Copyright 2026 Carlos Ulisses Flores (Codex Hash Ltda.)
"""Draw the README banner, finding cards and a bar chart from a spec, in five languages.

Purpose
-------
Draws every picture of the README from ``output/results.json`` (the program's own results for
the two frozen configs); no number is typed by hand. Claim map ("no picture without a claim"):
banner and card 1, the overestimate of the shared formula on Qwen3.8-27B at 256K context; card 2
and the chart, the cache that the declared architecture implies against the formula; card 3, the
same ratio on Gemma 4 26B A4B; card 4, how many layers of Qwen3.8-27B are full attention.

Inputs
------
``SPEC`` (see ``KIT.md``): per-language texts, a ``facts()`` callable, four cards, one chart.

Outputs
-------
``banner-<lang>-<theme>.svg``, ``cards-<lang>-<theme>.svg``, ``chart-<lang>-<theme>.svg`` for the
languages en, pt-BR, es, it, he and the themes light, dark.

How to run
----------
``python3 assets/brand/make_brand.py`` from the repository root (standard library only).

Status
------
Presentation of results already registered; nothing here is an analysis.

Author
------
Carlos Ulisses Flores, ORCID 0000-0002-6034-7765. https://github.com/ulissesflores/llm-memory-meter
"""

# ruff: noqa: E501

from __future__ import annotations

from html import escape
from pathlib import Path

FONT = "-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif"
MONO = "ui-monospace,SFMono-Regular,Menlo,Consolas,monospace"
LANGS = ("en", "pt-BR", "es", "it", "he")
MARKS = {
    "en": dict(rtl=False, thousands=",", decimal="."),
    "pt-BR": dict(rtl=False, thousands=".", decimal=","),
    "es": dict(rtl=False, thousands=".", decimal=","),
    "it": dict(rtl=False, thousands=".", decimal=","),
    "he": dict(rtl=True, thousands=",", decimal="."),
}
THEMES = {
    "dark": dict(
        bg="#0f1115",
        panel="#171a21",
        line="#343b47",
        ink="#e6e8ec",
        mute="#a3acb9",
        acc="#fb923c",
        on_acc="#2a1203",
        neg="#60a5fa",
        flat="#7b8696",
    ),
    "light": dict(
        bg="#ffffff",
        panel="#f3f5f8",
        line="#c6ccd6",
        ink="#1b1f27",
        mute="#4d5766",
        acc="#c2410c",
        on_acc="#ffffff",
        neg="#1d4ed8",
        flat="#8b95a5",
    ),
}


def fmt(value: float, lang: str, decimals: int = 0, sign: bool = False) -> str:
    """Format a number with the separators of the language (true minus sign, LRM in Hebrew)."""
    t = MARKS[lang]
    s = (
        f"{abs(value):,.{decimals}f}".replace(",", "\0")
        .replace(".", t["decimal"])
        .replace("\0", t["thousands"])
    )
    mark = "\u200e" if t["rtl"] else ""
    if value < 0:
        return mark + "\u2212" + s
    return mark + (("+" + s) if sign and value > 0 else s)


def wrap(s: str, width: int) -> list[str]:
    """Split text into lines of at most ``width`` characters, breaking only between words."""
    lines, cur = [], ""
    for w in s.split():
        if cur and len(cur) + 1 + len(w) > width:
            lines.append(cur)
            cur = w
        else:
            cur = f"{cur} {w}".strip()
    return lines + [cur]


def text(x, y, s, fill, size, weight=400, anchor="start", rtl=False, mono=False) -> str:
    """Return an SVG text element; ``anchor`` is visual (``start`` = left edge, also in RTL)."""
    d = ' direction="rtl" unicode-bidi="plaintext"' if rtl else ""
    if rtl and anchor in ("start", "end"):
        anchor = "end" if anchor == "start" else "start"
    fam = MONO if mono else FONT
    return (
        f'<text x="{x}" y="{y}" text-anchor="{anchor}"{d} font-family="{fam}" font-size="{size}" '
        f'font-weight="{weight}" fill="{fill}">{escape(s)}</text>'
    )


def svg(w: int, h: int, alt: str, body: list[str]) -> str:
    """Wrap drawing elements in an accessible SVG document."""
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
        f'role="img" aria-label="{escape(alt)}"><title>{escape(alt)}</title>{"".join(body)}</svg>\n'
    )


def mark_bars(x: int, y: int, c: dict) -> str:
    """Default mark: a panel with three horizontal bars, the first one in the accent colour."""
    g = [
        f'<rect x="{x}" y="{y}" width="150" height="150" rx="26" fill="{c["panel"]}" '
        f'stroke="{c["line"]}" stroke-width="2"/>'
    ]
    for i in range(3):
        ry = y + 26 + i * 38
        fill = c["acc"] if i == 0 else c["flat"]
        g.append(f'<rect x="{x + 26}" y="{ry}" width="98" height="28" rx="7" fill="{fill}"/>')
        g.append(
            f'<rect x="{x + 40}" y="{ry + 11}" width="{54 if i == 0 else 38}" height="6" rx="3" '
            f'fill="{c["on_acc"] if i == 0 else c["bg"]}" opacity="0.85"/>'
        )
    return "".join(g)


def mark_wave(x: int, y: int, c: dict) -> str:
    """Mark for noise and signal: a flat line with one accent spike inside a panel."""
    g = [
        f'<rect x="{x}" y="{y}" width="150" height="150" rx="26" fill="{c["panel"]}" '
        f'stroke="{c["line"]}" stroke-width="2"/>'
    ]
    pts = [
        (24, 80),
        (44, 74),
        (58, 86),
        (72, 70),
        (82, 92),
        (94, 60),
        (104, 98),
        (114, 76),
        (126, 82),
    ]
    path = " ".join(f"{'M' if i == 0 else 'L'}{x + px} {y + py}" for i, (px, py) in enumerate(pts))
    g.append(
        f'<path d="{path}" fill="none" stroke="{c["flat"]}" stroke-width="5" stroke-linecap="round" '
        f'stroke-linejoin="round"/>'
    )
    g.append(f'<circle cx="{x + 94}" cy="{y + 60}" r="9" fill="{c["acc"]}"/>')
    g.append(
        f'<line x1="{x + 24}" y1="{y + 118}" x2="{x + 126}" y2="{y + 118}" stroke="{c["line"]}" stroke-width="3"/>'
    )
    return "".join(g)


def mark_gap(x: int, y: int, c: dict) -> str:
    """Mark for an estimate against a measurement: a tall outlined bar beside a short accent bar."""
    g = [
        f'<rect x="{x}" y="{y}" width="150" height="150" rx="26" fill="{c["panel"]}" '
        f'stroke="{c["line"]}" stroke-width="2"/>'
    ]
    g.append(
        f'<rect x="{x + 28}" y="{y + 26}" width="38" height="98" rx="8" fill="none" '
        f'stroke="{c["flat"]}" stroke-width="5" stroke-dasharray="9 7"/>'
    )
    g.append(f'<rect x="{x + 84}" y="{y + 100}" width="38" height="24" rx="8" fill="{c["acc"]}"/>')
    g.append(
        f'<line x1="{x + 24}" y1="{y + 126}" x2="{x + 126}" y2="{y + 126}" stroke="{c["line"]}" stroke-width="3"/>'
    )
    return "".join(g)


MARK_FUNCS = {"bars": mark_bars, "wave": mark_wave, "gap": mark_gap}


def banner(spec: dict, lang: str, theme: str, facts: dict) -> str:
    """Return the README banner for one language and theme (``{name}`` fields of the tag are filled from ``spec["vars"]``)."""
    c, T = THEMES[theme], spec["text"][lang]
    tag = T["tag"].format(**spec["vars"](facts, lang)) if "vars" in spec else T["tag"]
    rtl = MARKS[lang]["rtl"]
    w, h = 1280, 300
    body = [f'<rect width="{w}" height="{h}" rx="18" fill="{c["bg"]}"/>']
    mark = MARK_FUNCS[spec.get("mark", "bars")]
    if rtl:
        body.append(mark(w - 70 - 150, 75, c))
        ax = w - 70 - 150 - 36
    else:
        body.append(mark(70, 75, c))
        ax = 70 + 150 + 36
    side = "end" if rtl else "start"
    body.append(text(ax, 110, spec["repo"], c["acc"], 20, 600, side, mono=True))
    body.append(
        text(
            ax,
            168,
            T["title"],
            c["ink"],
            min(56, int(930 / (len(T["title"]) * 0.52))),
            700,
            side,
            rtl,
        )
    )
    for k, line in enumerate(wrap(tag, 78 if not rtl else 66)):
        body.append(text(ax, 212 + k * 30, line, c["ink"], 22, 400, side, rtl))
    body.append(text(ax, 276, T["chips"], c["mute"], 16, 400, side, rtl))
    return svg(w, h, f"{spec['repo']}: {tag}", body)


def cards(spec: dict, lang: str, theme: str, facts: dict) -> str:
    """Return the four finding cards; ``spec["cards"]`` gives value callables and tones."""
    c, T = THEMES[theme], spec["text"][lang]
    rtl = MARKS[lang]["rtl"]
    shown = [card["value"](facts, lang) for card in spec["cards"]]
    w, h, cw, gap = 1280, 220, 292, 20
    body = [f'<rect width="{w}" height="{h}" rx="18" fill="{c["bg"]}"/>']
    order = list(range(4))
    if rtl:
        order.reverse()
    for pos, i in enumerate(order):
        x = 30 + pos * (cw + gap)
        body.append(
            f'<rect x="{x}" y="24" width="{cw}" height="172" rx="14" fill="{c["panel"]}" '
            f'stroke="{c["line"]}" stroke-width="1.5"/>'
        )
        cx = x + cw - 24 if rtl else x + 24
        anchor = "end" if rtl else "start"
        fill = c.get(spec["cards"][i].get("tone", "ink"), c["ink"])
        size = 50 if len(shown[i]) <= 8 else 38
        body.append(text(cx, 90, shown[i], fill, size, 700, anchor))
        label = (
            T["cards"][i].format(**spec["vars"](facts, lang)) if "vars" in spec else T["cards"][i]
        )
        for k, line in enumerate(wrap(label, 30 if not rtl else 26)[:4]):
            body.append(text(cx, 124 + k * 21, line, c["ink"], 15, 400, anchor, rtl))
    v = spec["vars"](facts, lang) if "vars" in spec else {}
    alt = "; ".join(f"{n} {lbl.format(**v)}" for n, lbl in zip(shown, T["cards"], strict=True))
    return svg(w, h, alt, body)


def chart(spec: dict, lang: str, theme: str, facts: dict) -> str:
    """Return a horizontal bar chart: one bar per row of ``spec["chart"]["rows"]``, common scale."""
    c, T = THEMES[theme], spec["text"][lang]
    ch = spec["chart"]
    rtl = MARKS[lang]["rtl"]
    rows = [(r["label"][lang], r["value"](facts), r.get("tone", "flat")) for r in ch["rows"]]
    dec = ch.get("decimals", 0)
    w = 1280
    top, rh = 96, 52
    h = top + rh * len(rows) + 70
    vmax = max(abs(v) for _, v, _ in rows)
    lab_w, val_w = 420, 150
    x0 = w - 40 - lab_w if rtl else 40 + lab_w
    span = w - 80 - lab_w - val_w
    body = [f'<rect width="{w}" height="{h}" rx="18" fill="{c["bg"]}"/>']
    body.append(
        text(
            w - 40 if rtl else 40,
            52,
            T["chart_title"],
            c["ink"],
            min(26, int(1160 / (len(T["chart_title"]) * 0.56))),
            700,
            "end" if rtl else "start",
            rtl,
        )
    )
    for i, (label, v, tone) in enumerate(rows):
        y = top + i * rh
        n = max(2, round(span * abs(v) / vmax)) if vmax else 2
        fill = c.get(tone, c["flat"])
        if rtl:
            bx = x0 - n
            body.append(f'<rect x="{bx}" y="{y}" width="{n}" height="30" rx="6" fill="{fill}"/>')
            body.append(text(w - 40, y + 21, label, c["ink"], 18, 500, "end", True))
            body.append(text(bx - 14, y + 22, fmt(v, lang, dec), c["ink"], 19, 700, "end"))
        else:
            body.append(f'<rect x="{x0}" y="{y}" width="{n}" height="30" rx="6" fill="{fill}"/>')
            body.append(text(40, y + 21, label, c["ink"], 18, 500, "start"))
            body.append(text(x0 + n + 14, y + 22, fmt(v, lang, dec), c["ink"], 19, 700, "start"))
    foot = ch.get("note", {}).get(lang, "")
    if foot:
        body.append(
            text(
                w - 40 if rtl else 40,
                h - 24,
                foot,
                c["mute"],
                15,
                400,
                "end" if rtl else "start",
                rtl,
            )
        )
    alt = f"{T['chart_title']}: " + "; ".join(f"{a} {fmt(v, lang, dec)}" for a, v, _ in rows)
    return svg(w, h, alt, body)


def write_all(spec: dict, out: Path, facts: dict) -> list[str]:
    """Write every SVG and return the file names."""
    names = []
    for lang in LANGS:
        for theme in THEMES:
            drawn = {
                "banner": banner(spec, lang, theme, facts),
                "cards": cards(spec, lang, theme, facts),
                "chart": chart(spec, lang, theme, facts),
            }
            for kind, source in drawn.items():
                name = f"{kind}-{lang}-{theme}.svg"
                (out / name).write_text(source, encoding="utf-8")
                names.append(name)
    return names


# --------------------------------------------------------------------------------------------
# Repository-specific part: where each number comes from, and the five-language texts.
# --------------------------------------------------------------------------------------------

import json  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]
OUT = Path(__file__).resolve().parent
LONG = "262144"  # the 256K context of both models, as a key of output/results.json


def measure() -> dict:
    """Read every number the pictures show from ``output/results.json``.

    Returns
    -------
    dict
        Cache and total footprint (Q4_K_M weights plus cache) of Qwen3.8-27B at 256K context,
        formula against declared architecture, the two ratios and the layer counts; also written to
        ``facts.json`` and locked by ``test_brand_numbers.py``.
    """
    res = json.loads((ROOT / "output" / "results.json").read_text(encoding="utf-8"))
    q = res["Qwen3.8-27B"]["measurement"]
    weights = q["weights"]["Q4_K_M (4.89 bpw)"]["GiB"]
    viral, real = q["cache"][LONG]["viral_GiB"], q["cache"][LONG]["real_GiB"]
    return {
        "qwen_viral": viral,
        "qwen_real": real,
        "qwen_x": q["cache"][LONG]["overestimate_x"],
        "weights": weights,
        "total_viral": viral + weights,
        "total_real": real + weights,
        "total_x": (viral + weights) / (real + weights),
        "layers": q["architecture"]["layers"],
        "full_layers": q["architecture"]["layer_counts"]["full_attention"],
        "context": int(LONG),
    }


def _vars(f: dict, lang: str) -> dict:
    return {
        "viral": fmt(f["qwen_viral"], lang, 0),
        "real": fmt(f["qwen_real"], lang, 2),
        "x": fmt(f["qwen_x"], lang, 1),
        "nlayers": f["layers"],
        "nrest": f["layers"] - f["full_layers"],
    }


def _row(en, pt, es, it, he):
    return {"en": en, "pt-BR": pt, "es": es, "it": it, "he": he}


SPEC = {
    "repo": "llm-memory-meter",
    "mark": "gap",
    "vars": _vars,
    "text": {
        "en": dict(
            title="The simple memory formula is outdated",
            tag="On Qwen3.8-27B at 256K context it predicts {viral} GiB of KV cache; the model's own config says {real} GiB, {x}x less.",
            chips="reads the model's own config.json  ·  no dependencies  ·  sealed SHA-256 chain",
            cards=[
                "overestimate of the KV cache of Qwen3.8-27B at 256K context by the shared formula",
                "GiB of KV cache the model declares at 256K, against {viral} GiB from the formula",
                "overestimate of the whole footprint, Q4_K_M weights plus cache, at the same context",
                "layers of Qwen3.8-27B whose cache grows with the context; the other {nrest} keep a constant state",
            ],
            chart_title="Qwen3.8-27B at 256K context: shared formula against declared architecture (GiB)",
            note="Theoretical floors from the models' own config.json at batch 1, BF16 attention cache and FP32 recurrent state; no model was run.",
        ),
        "pt-BR": dict(
            title="A fórmula simples de memória está desatualizada",
            tag="No Qwen3.8-27B com contexto de 256K ela prevê {viral} GiB de cache KV; o config do próprio modelo diz {real} GiB, {x}x menos.",
            chips="lê o config.json do próprio modelo  ·  sem dependências  ·  cadeia SHA-256 selada",
            cards=[
                "de superestimativa do cache KV do Qwen3.8-27B com contexto de 256K pela fórmula repetida",
                "GiB de cache KV que o modelo declara em 256K, contra {viral} GiB da fórmula",
                "de superestimativa da pegada inteira, pesos Q4_K_M mais cache, no mesmo contexto",
                "camadas do Qwen3.8-27B cujo cache cresce com o contexto; as outras {nrest} mantêm um estado constante",
            ],
            chart_title="Qwen3.8-27B com contexto de 256K: fórmula repetida contra arquitetura declarada (GiB)",
            note="Pisos teóricos a partir do config.json dos próprios modelos, lote 1, cache de atenção em BF16 e estado recorrente em FP32; nenhum modelo foi executado.",
        ),
        "es": dict(
            title="La fórmula simple de memoria está desactualizada",
            tag="En Qwen3.8-27B con contexto de 256K predice {viral} GiB de caché KV; el config del propio modelo dice {real} GiB, {x}x menos.",
            chips="lee el config.json del propio modelo  ·  sin dependencias  ·  cadena SHA-256 sellada",
            cards=[
                "de sobreestimación de la caché KV de Qwen3.8-27B con contexto de 256K por la fórmula repetida",
                "GiB de caché KV que el modelo declara en 256K, frente a {viral} GiB de la fórmula",
                "de sobreestimación de la huella completa, pesos Q4_K_M más caché, en el mismo contexto",
                "capas de Qwen3.8-27B cuya caché crece con el contexto; las otras {nrest} mantienen un estado constante",
            ],
            chart_title="Qwen3.8-27B con contexto de 256K: fórmula repetida frente a arquitectura declarada (GiB)",
            note="Pisos teóricos a partir del config.json de los propios modelos, lote 1, caché de atención en BF16 y estado recurrente en FP32; no se ejecutó ningún modelo.",
        ),
        "it": dict(
            title="La formula semplice di memoria è superata",
            tag="Su Qwen3.8-27B con contesto di 256K prevede {viral} GiB di cache KV; il config del modello stesso dice {real} GiB, {x}x in meno.",
            chips="legge il config.json del modello stesso  ·  nessuna dipendenza  ·  catena SHA-256 sigillata",
            cards=[
                "di sovrastima della cache KV di Qwen3.8-27B con contesto di 256K da parte della formula ripetuta",
                "GiB di cache KV che il modello dichiara a 256K, contro {viral} GiB della formula",
                "di sovrastima dell'ingombro totale, pesi Q4_K_M più cache, allo stesso contesto",
                "layer di Qwen3.8-27B la cui cache cresce con il contesto; gli altri {nrest} mantengono uno stato costante",
            ],
            chart_title="Qwen3.8-27B con contesto di 256K: formula ripetuta contro architettura dichiarata (GiB)",
            note="Limiti teorici dal config.json dei modelli stessi, batch 1, cache di attenzione in BF16 e stato ricorrente in FP32; nessun modello è stato eseguito.",
        ),
        "he": dict(
            title="נוסחת הזיכרון הפשוטה מיושנת",
            tag="ב-Qwen3.8-27B עם הקשר של 256K היא מנבאת {viral} GiB של מטמון KV; ה-config של המודל עצמו אומר {real} GiB, פי {x} פחות.",
            chips="קורא את ה-config.json של המודל עצמו  ·  ללא תלויות  ·  שרשרת SHA-256 חתומה",
            cards=[
                "הערכת-יתר של הנוסחה הנפוצה למטמון KV של Qwen3.8-27B, בהקשר של 256K",
                "GiB של מטמון KV שהמודל מצהיר עליהם ב-256K, מול {viral} GiB מהנוסחה",
                "הערכת-יתר של הנפח הכולל, משקלות Q4_K_M ועוד המטמון, באותו הקשר",
                "שכבות של Qwen3.8-27B שהמטמון שלהן גדל עם ההקשר; ‏{nrest} האחרות שומרות מצב קבוע",
            ],
            chart_title="הנוסחה הנפוצה מול הארכיטקטורה המוצהרת ב-Qwen3.8-27B, בהקשר של ‎256K‎ (GiB)",
            note="רצפות תיאורטיות מה-config.json של המודלים עצמם, אצווה 1, מטמון קשב ב-BF16 ומצב נשנה ב-FP32; לא הורץ שום מודל.",
        ),
    },
    "cards": [
        {"value": lambda f, lang: fmt(f["qwen_x"], lang, 1) + "x", "tone": "acc"},
        {"value": lambda f, lang: fmt(f["qwen_real"], lang, 2), "tone": "acc"},
        {"value": lambda f, lang: fmt(f["total_x"], lang, 1) + "x", "tone": "ink"},
        {"value": lambda f, lang: f"{f['full_layers']}/{f['layers']}", "tone": "neg"},
    ],
    "chart": {
        "decimals": 2,
        "rows": [
            {
                "label": _row(
                    "KV cache, shared formula",
                    "Cache KV, fórmula repetida",
                    "Caché KV, fórmula repetida",
                    "Cache KV, formula ripetuta",
                    "מטמון KV לפי הנוסחה הנפוצה",
                ),
                "value": lambda f: f["qwen_viral"],
                "tone": "flat",
            },
            {
                "label": _row(
                    "KV cache, declared architecture",
                    "Cache KV, arquitetura declarada",
                    "Caché KV, arquitectura declarada",
                    "Cache KV, architettura dichiarata",
                    "מטמון KV לפי הארכיטקטורה המוצהרת",
                ),
                "value": lambda f: f["qwen_real"],
                "tone": "acc",
            },
            {
                "label": _row(
                    "Cache + Q4_K_M weights, shared formula",
                    "Cache + pesos Q4_K_M, fórmula repetida",
                    "Caché + pesos Q4_K_M, fórmula repetida",
                    "Cache + pesi Q4_K_M, formula ripetuta",
                    "מטמון + משקלות Q4_K_M לפי הנוסחה",
                ),
                "value": lambda f: f["total_viral"],
                "tone": "flat",
            },
            {
                "label": _row(
                    "Cache + Q4_K_M weights, declared",
                    "Cache + pesos Q4_K_M, declarada",
                    "Caché + pesos Q4_K_M, declarada",
                    "Cache + pesi Q4_K_M, dichiarata",
                    "מטמון + משקלות Q4_K_M לפי הארכיטקטורה",
                ),
                "value": lambda f: f["total_real"],
                "tone": "acc",
            },
        ],
    },
}
for _lang, _t in SPEC["text"].items():
    SPEC["chart"].setdefault("note", {})[_lang] = _t["note"]


def main() -> None:
    """Write ``facts.json`` and every SVG next to this file."""
    facts = measure()
    (OUT / "facts.json").write_text(json.dumps(facts, indent=2) + "\n", encoding="utf-8")
    names = write_all(SPEC, OUT, facts)
    print(f"{len(names)} images + facts.json")


if __name__ == "__main__":
    main()
