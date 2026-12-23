# SPDX-License-Identifier: Apache-2.0
# Copyright 2026 Carlos Ulisses Flores (Codex Hash Ltda.)
"""Draw the README banner, finding cards and a bar chart from a spec, in five languages.

Purpose
-------
Draws the banner, the cards and the chart with result values read from ``output/results.json``. Claim map ("no picture without a claim"): card 1, MLPerf Inference datacenter result rows of rounds v5.0, v5.1 and v6.0 with the power flag, over all submitters (31 of 1,956); card 2, the NVIDIA rows among them with the flag (0 of 170); card 3, the Southern Pashto to English energy ratio as printed in Table 1 of the preprint (179x); card 4, the share of Microsoft's Latin America total that the Table 15 locations do not account for (99.04%); the chart, the five PJM capacity auction clearing prices; the banner states the first two cards. Each figure says what the cited document contains, not why.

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
Carlos Ulisses Flores, ORCID 0000-0002-6034-7765. https://github.com/ulissesflores/ai-energy-claim-provenance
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
        for k, line in enumerate(wrap(label, 30 if not rtl else 26)[:3]):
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
        bare = v == 0 and not ch.get("zero_stub", True)  # a zero draws no bar when the spec says so
        n = 0 if bare else n
        fill = c.get(tone, c["flat"])
        if rtl:
            bx = x0 - n
            if not bare:
                body.append(
                    f'<rect x="{bx}" y="{y}" width="{n}" height="30" rx="6" fill="{fill}"/>'
                )
            body.append(text(w - 40, y + 21, label, c["ink"], 18, 500, "end", True))
            body.append(text(bx - 14, y + 22, fmt(v, lang, dec), c["ink"], 19, 700, "end"))
        else:
            if not bare:
                body.append(
                    f'<rect x="{x0}" y="{y}" width="{n}" height="30" rx="6" fill="{fill}"/>'
                )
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


def measure() -> dict:
    """Read every number the pictures show from the derived results.

    Returns
    -------
    dict
        The MLPerf counts (datacenter rows and those with the power flag, for all submitters and
        for NVIDIA), the Southern Pashto to English ratio of Table 1, the share of Microsoft's
        Latin America total not accounted for by the Table 15 locations, and the five PJM
        clearing prices with their delivery years; also written to ``facts.json`` and locked by
        ``test_brand_numbers.py``.
    """
    r = json.loads((ROOT / "output" / "results.json").read_text(encoding="utf-8"))
    ml, deng, ms, pjm = (
        r["mlperf_power"],
        r["deng_languages"],
        r["microsoft_locations"],
        r["pjm_auctions"],
    )
    out = {
        "nvidia_rows": ml["nvidia_datacenter_rows_total"],
        "nvidia_power": ml["nvidia_datacenter_rows_with_power_total"],
        "all_rows": sum(v["datacenter_rows"] for v in ml["rounds"].values()),
        "all_power": sum(v["datacenter_rows_with_power"] for v in ml["rounds"].values()),
        "pashto_ratio": deng["table_1_english_pashto_ratio"],
        "unlocated_pct": round(ms["latin_america_unlocated_pct"], 2),
    }
    for year, price in zip(pjm["delivery_years"], pjm["prices_usd_mw_day"], strict=True):
        out["pjm_" + year[:4]] = price
    return out


def _vars(f: dict, lang: str) -> dict:
    """Return the numbers substituted into the texts of ``lang``; isolated left to right in Hebrew."""
    v = {
        "n": fmt(f["nvidia_rows"], lang, 0),
        "z": fmt(f["nvidia_power"], lang, 0),
        "a": fmt(f["all_rows"], lang, 0),
        "w": fmt(f["all_power"], lang, 0),
        "p": fmt(f["pashto_ratio"], lang, 0) + "x",
        "u": fmt(f["unlocated_pct"], lang, 2) + "%",
    }
    if MARKS[lang]["rtl"]:
        v = {k: "\u2066" + x + "\u2069" for k, x in v.items()}
    return v


def _iso(lang: str, s: str) -> str:
    """Wrap ``s`` as a left-to-right isolate when ``lang`` is written right to left."""
    return "\u2066" + s + "\u2069" if MARKS[lang]["rtl"] else s


SPEC = {
    "repo": "ai-energy-claim-provenance",
    "mark": "bars",
    "vars": _vars,
    "text": {
        "en": dict(
            title="AI energy claims, traced",
            tag="In the MLPerf Inference: Datacenter ledgers, {w} of {a} result rows carry the power flag; NVIDIA, {z} of {n}.",
            chips="five sets of numbers  ·  frozen primary sources  ·  sealed SHA-256 chain",
            cards=[
                "datacenter result rows with the power flag (MLPerf v5.0, v5.1, v6.0)",
                "NVIDIA result rows with the power flag, same rounds",
                "energy of Southern Pashto against English (Table 1 of the preprint)",
                "of Microsoft's Latin America total not accounted for by Table 15 locations",
            ],
            chart_title="PJM capacity auction clearing price (USD per MW-day)",
            note="PJM Base Residual Auction reports, five delivery years.",
            rows=("2024/2025", "2025/2026", "2026/2027", "2027/2028", "2028/2029"),
        ),
        "pt-BR": dict(
            title="Alegações de energia da IA, rastreadas",
            tag="Nos registros do MLPerf Inference: Datacenter, {w} de {a} linhas de resultado trazem o indicador de potência; NVIDIA, {z} de {n}.",
            chips="cinco conjuntos de números  ·  fontes primárias congeladas  ·  cadeia SHA-256 selada",
            cards=[
                "linhas de datacenter com o indicador de potência (MLPerf v5.0, v5.1, v6.0)",
                "linhas da NVIDIA com o indicador, mesmas rodadas",
                "energia do pashto do sul contra o inglês (Tabela 1 do preprint)",
                "do total da Microsoft na América Latina não explicado pelos locais da Tabela 15",
            ],
            chart_title="Preço de liquidação do leilão de capacidade da PJM (USD por MW-dia)",
            note="Relatórios dos Base Residual Auctions da PJM, cinco anos de entrega.",
            rows=("2024/2025", "2025/2026", "2026/2027", "2027/2028", "2028/2029"),
        ),
        "es": dict(
            title="Afirmaciones de energía de la IA, trazadas",
            tag="En los registros de MLPerf Inference: Datacenter, {w} de {a} filas de resultado traen el indicador de potencia; NVIDIA, {z} de {n}.",
            chips="cinco conjuntos de números  ·  fuentes primarias congeladas  ·  cadena SHA-256 sellada",
            cards=[
                "filas de datacenter con el indicador de potencia (MLPerf v5.0, v5.1, v6.0)",
                "filas de NVIDIA con el indicador, mismas rondas",
                "energía del pastún del sur frente al inglés (Tabla 1 del preprint)",
                "del total de Microsoft en América Latina no explicado por la Tabla 15",
            ],
            chart_title="Precio de cierre de la subasta de capacidad de PJM (USD por MW-día)",
            note="Informes de las Base Residual Auctions de PJM, cinco años de entrega.",
            rows=("2024/2025", "2025/2026", "2026/2027", "2027/2028", "2028/2029"),
        ),
        "it": dict(
            title="Le affermazioni sull'energia dell'IA, tracciate",
            tag="Nei registri di MLPerf Inference: Datacenter, {w} righe di risultato su {a} riportano l'indicatore di potenza; NVIDIA, {z} di {n}.",
            chips="cinque gruppi di numeri  ·  fonti primarie congelate  ·  catena SHA-256 sigillata",
            cards=[
                "righe datacenter con l'indicatore di potenza (MLPerf v5.0, v5.1, v6.0)",
                "righe NVIDIA con l'indicatore, stessi round",
                "energia del pashto meridionale rispetto all'inglese (Tabella 1 del preprint)",
                "del totale di Microsoft in America Latina non spiegato dalla Tabella 15",
            ],
            chart_title="Prezzo di chiusura dell'asta di capacità PJM (USD per MW-giorno)",
            note="Rapporti delle Base Residual Auction PJM, cinque anni di consegna.",
            rows=("2024/2025", "2025/2026", "2026/2027", "2027/2028", "2028/2029"),
        ),
        "he": dict(
            title="טענות האנרגיה של הבינה המלאכותית, במעקב",
            tag="ברישומים של MLPerf Inference: Datacenter, {w} מתוך {a} שורות תוצאה נושאות את סימון ההספק; NVIDIA, {z} מתוך {n}.",
            chips="חמש קבוצות מספרים  ·  מקורות ראשוניים קפואים  ·  שרשרת SHA-256 עם חותם",
            cards=[
                "שורות תוצאה של מרכזי נתונים עם סימון ההספק (v5.0, v5.1, v6.0)",
                "שורות של NVIDIA עם הסימון, אותם סבבים",
                "אנרגיה לפשטו הדרומית מול אנגלית (טבלה 1 של הפרה-פרינט)",
                "מהסך של Microsoft באמריקה הלטינית אינם מוסברים בטבלה 15",
            ],
            chart_title="מחיר הסליקה במכרז הקיבולת של PJM (דולר למגה-וואט ליום)",
            note="דוחות Base Residual Auction של PJM, חמש שנות אספקה.",
            rows=("2024/2025", "2025/2026", "2026/2027", "2027/2028", "2028/2029"),
        ),
    },
    "cards": [
        {
            "value": lambda f, lang: _iso(
                lang, fmt(f["all_power"], lang, 0) + "/" + fmt(f["all_rows"], lang, 0)
            ),
            "tone": "acc",
        },
        {
            "value": lambda f, lang: _iso(
                lang, fmt(f["nvidia_power"], lang, 0) + "/" + fmt(f["nvidia_rows"], lang, 0)
            ),
            "tone": "neg",
        },
        {"value": lambda f, lang: _iso(lang, fmt(f["pashto_ratio"], lang, 0) + "x"), "tone": "ink"},
        {
            "value": lambda f, lang: _iso(lang, fmt(f["unlocated_pct"], lang, 2) + "%"),
            "tone": "acc",
        },
    ],
    "chart": {"decimals": 2, "rows": []},
}

for _i, _year in enumerate(("2024", "2025", "2026", "2027", "2028")):
    SPEC["chart"]["rows"].append(
        {
            "label": {lang: t["rows"][_i] for lang, t in SPEC["text"].items()},
            "value": (lambda key: lambda f: f[key])("pjm_" + _year),
            "tone": "flat" if _year == "2024" else "acc",
        }
    )


def _fill_notes(facts: dict) -> None:
    """Put the chart note of each language into the chart spec."""
    for lang, t in SPEC["text"].items():
        SPEC["chart"].setdefault("note", {})[lang] = t["note"].format(**_vars(facts, lang))


def main() -> None:
    """Write ``facts.json`` and every SVG next to this file."""
    facts = measure()
    _fill_notes(facts)
    (OUT / "facts.json").write_text(json.dumps(facts, indent=2) + "\n", encoding="utf-8")
    names = write_all(SPEC, OUT, facts)
    print(f"{len(names)} images + facts.json")


if __name__ == "__main__":
    main()
