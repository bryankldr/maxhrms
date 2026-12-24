"""Custom xhtml2pdf tag that renders the "Key metrics" (KPI) table.

pisa derives HTML-table column widths purely from cell content and ignores
every width hint (CSS width, the width attribute, colgroup, padding), so a
Metric|Notes|Value layout can never be proportioned like a normal report —
the numeric columns starve while the text columns absorb the leftover space.

``<kpitbl>`` sidesteps the HTML table engine entirely: it builds a real
``reportlab.platypus.Table`` whose percentage ``colWidths`` ReportLab
distributes proportionally across the frame width — the same auto-fit a
browser gives an HTML table.

The Django template cannot pass structured data through HTML attributes
safely (quoting/escaping), so export_pdf registers the KPI payload here
under a one-shot token and the template only emits ``<kpitbl id="...">``.
"""

from __future__ import annotations

import os
import threading
import uuid
from xml.sax.saxutils import escape

_TABLES: dict[str, dict] = {}
_lock = threading.Lock()
_registered = False
_font_ready = False

_FONT = "PoppinsR"
_FONT_FALLBACK = "Helvetica"


def register_kpi_table(payload: dict) -> str:
    """Store a table payload and return the token for the template.

    Despite the name this registers ANY report table — the ``style`` key in
    the payload picks the visual variant (``"kpi"`` default, ``"plain"`` for
    compact chart-data tables).
    """
    token = uuid.uuid4().hex
    with _lock:
        _TABLES[token] = payload
    return token


def _pop(token: str):
    with _lock:
        return _TABLES.pop(token, None)


def _font_ok() -> bool:
    try:
        from reportlab.pdfbase import pdfmetrics

        return _FONT in pdfmetrics.getRegisteredFontNames()
    except Exception:
        return False


def _active_font() -> str:
    return _FONT if _font_ok() else _FONT_FALLBACK


def _ensure_font() -> str:
    """Register the bundled Poppins face for platypus Paragraphs."""
    global _font_ready
    if not _font_ready:
        try:
            from django.conf import settings
            from reportlab.pdfbase import pdfmetrics
            from reportlab.pdfbase.ttfonts import TTFont

            path = os.path.join(
                settings.BASE_DIR,
                "payroll/static/payroll/fonts/Poppins_Regular.ttf",
            )
            if os.path.exists(path):
                pdfmetrics.registerFont(TTFont(_FONT, path))
        except Exception:
            pass
        _font_ready = True
    return _active_font()


# ---------------------------------------------------------------------------
# Column proportions: measure each column's widest cell and turn the natural
# widths into percentage weights. ReportLab then splits the frame width
# proportionally — long text columns get more room, numeric columns keep a
# guaranteed minimum share instead of collapsing to their content width.
# ---------------------------------------------------------------------------

def _column_fractions(data: dict) -> list[str]:
    from reportlab.pdfbase.pdfmetrics import stringWidth

    st = _STYLES.get(data.get("style") or "kpi", _STYLES["kpi"])
    headers = data["headers"]
    rows = data["rows"]
    aligns = data["aligns"]
    font = _active_font()
    size = st["font_size"]

    naturals = []
    for col in range(len(headers)):
        texts = [str(headers[col] or "")]
        for row in rows:
            cell = row[col] if col < len(row) else ""
            texts.append(
                str(cell if not isinstance(cell, dict) else cell.get("text", ""))
            )
        widest = max((stringWidth(t, font, size) for t in texts), default=0.0)
        # Text columns wrap, so their useful minimum is far below the full
        # string width; cap them so one long hint cannot swallow the row.
        cap = 190.0 if aligns[col] == "left" else 85.0
        naturals.append(min(widest, cap) + 12.0)  # + cell padding

    total = sum(naturals) or 1.0
    fracs = [n / total * 100.0 for n in naturals]

    # Guarantee every column a usable share, then renormalize to 100 %.
    mins = [16.0 if a == "left" else 10.0 for a in aligns]
    for i in range(len(fracs)):
        if fracs[i] < mins[i]:
            fracs[i] = mins[i]
    norm = sum(fracs) or 1.0
    return [f"{f / norm * 100.0:.2f}%" for f in fracs]


# ---------------------------------------------------------------------------
# Table construction
# ---------------------------------------------------------------------------

_ALIGN = {"left": 0, "right": 2}  # TA_LEFT / TA_RIGHT

# Per-style palettes. "kpi" is the branded Key-metrics look; "plain" is a
# compact neutral table for chart source data.
_STYLES = {
    "kpi": {
        "font_size": 9,
        "leading": 12,
        "header_bg": "#E54F38",
        "header_fg": "#FFFFFF",
        "border": "#DDDDDD",
        "row_even": "#FEF6F5",
        "text": "#333333",
        "hint": "#777777",
        "value": "#AC3B2A",
        "delta_up": "#1B7A45",
        "delta_down": "#B42318",
        "delta_flat": "#666666",
        "pad_x": 4.5,
        "pad_y": 3,
        "space": 4,
    },
    "plain": {
        "font_size": 7.5,
        "leading": 9.5,
        "header_bg": "#E54F38",
        "header_fg": "#FFFFFF",
        "border": "#DDDDDD",
        "row_even": "#FEF6F5",
        "text": "#333333",
        "hint": "#777777",
        "value": "#333333",
        "delta_up": "#1B7A45",
        "delta_down": "#B42318",
        "delta_flat": "#666666",
        "pad_x": 3,
        "pad_y": 1.5,
        "space": 1,
    },
}


def _hex(value: str):
    from reportlab.lib import colors

    return colors.HexColor(value)


def _styles(st: dict):
    from reportlab.lib.styles import ParagraphStyle

    cache = {}

    def style(align="left", color=None):
        color = color or st["text"]
        key = (align, color, _active_font())
        if key not in cache:
            cache[key] = ParagraphStyle(
                f"tbl_{abs(hash(key))}",
                alignment=_ALIGN.get(align, 0),
                textColor=_hex(color),
                fontName=_active_font(),
                fontSize=st["font_size"],
                leading=st["leading"],
            )
        return cache[key]

    return style


def _para(text, style_fn, align="left", color=None):
    from reportlab.platypus import Paragraph

    return Paragraph(escape(str(text or "")), style_fn(align, color))


def _build_table(data: dict):
    from reportlab.platypus import Table, TableStyle

    st = _STYLES.get(data.get("style") or "kpi", _STYLES["kpi"])
    _ensure_font()
    style_fn = _styles(st)
    headers = data["headers"]
    rows = data["rows"]
    aligns = data["aligns"]
    value_col = data.get("value_col")
    delta_col = data.get("delta_col")
    deltas = data.get("deltas") or []
    hint_col = data.get("hint_col")

    body = [
        [_para(h, style_fn, "center", st["header_fg"]) for h in headers]
    ]
    for i, row in enumerate(rows):
        cells = []
        for col in range(len(headers)):
            raw = row[col] if col < len(row) else ""
            if isinstance(raw, dict):
                text = raw.get("text", "")
            else:
                text = raw
            kind = "text"
            if col == value_col:
                kind = "value"
            elif col == delta_col:
                direction = deltas[i] if i < len(deltas) else "flat"
                kind = f"delta_{direction}"
            elif col == hint_col:
                kind = "hint"
            color = {
                "value": st["value"],
                "hint": st["hint"],
                "delta_up": st["delta_up"],
                "delta_down": st["delta_down"],
            }.get(kind, st["text"])
            cells.append(_para(text, style_fn, aligns[col], color))
        body.append(cells)

    nrows = len(body)
    col_widths = _column_fractions(data)

    commands = [
        ("BACKGROUND", (0, 0), (-1, 0), _hex(st["header_bg"])),
        ("GRID", (0, 0), (-1, -1), 0.5, _hex(st["border"])),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), st["pad_x"]),
        ("RIGHTPADDING", (0, 0), (-1, -1), st["pad_x"]),
        ("TOPPADDING", (0, 0), (-1, -1), st["pad_y"]),
        ("BOTTOMPADDING", (0, 0), (-1, -1), st["pad_y"]),
        ("SPACEBEFORE", (0, 0), (-1, -1), st["space"]),
        ("SPACEAFTER", (0, 0), (-1, -1), st["space"]),
    ]
    # Zebra striping on data rows (table row 0 is the header).
    for r in range(2, nrows, 2):
        commands.append(("BACKGROUND", (0, r), (-1, r), _hex(st["row_even"])))

    table = Table(body, colWidths=col_widths, repeatRows=1, hAlign="LEFT")
    table.setStyle(TableStyle(commands))
    return table


# ---------------------------------------------------------------------------
# pisa tag
# ---------------------------------------------------------------------------

class pisaTagKPITBL:
    """Resolved as ``pisaTagKPITBL`` for ``<kpitbl>`` via parser.py's
    ``globals().get("pisaTag" + tag.upper())`` convention."""

    def __init__(self, node, attr) -> None:
        self.node = node
        self.attr = attr

    def start(self, c) -> None:
        token = ""
        try:
            token = self.node.getAttribute("id") or ""
        except Exception:
            token = ""
        data = _pop(token) if token else None
        if not data:
            return
        try:
            c.addPara()
            c.addStory(_build_table(data))
        except Exception:
            # A broken KPI table must never sink the whole export.
            import logging

            logging.getLogger(__name__).exception("kpitbl render failed")

    def end(self, c) -> None:
        pass


def ensure_kpi_tag_registered() -> None:
    """Inject the table tags into ``xhtml2pdf.parser`` globals once.

    ``<kpitbl>`` and ``<rtbl>`` resolve to the same class — the payload's
    ``style`` key picks the visual variant.
    """
    global _registered
    if _registered:
        return
    import xhtml2pdf.parser as pisa_parser

    pisa_parser.pisaTagKPITBL = pisaTagKPITBL
    pisa_parser.pisaTagRTBL = pisaTagKPITBL
    _registered = True
