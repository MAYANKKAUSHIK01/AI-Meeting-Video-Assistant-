"""
utils/pdf_exporter.py
─────────────────────────────────────────────────────────────────────────────
PDF export for LENS meeting summaries.

Uses reportlab (pure Python) — no system dependencies.
Returns PDF bytes suitable for Streamlit's st.download_button.

Usage:
    from utils.pdf_exporter import export_to_pdf
    pdf_bytes = export_to_pdf(result)
    st.download_button("📥 Export PDF", pdf_bytes, "meeting_summary.pdf", "application/pdf")
"""

from __future__ import annotations

import io
from datetime import datetime, timezone

try:
    from reportlab.lib.pagesizes import A4
    from reportlab.lib.units import cm
    from reportlab.lib import colors
    from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
    from reportlab.lib.enums import TA_LEFT, TA_CENTER, TA_RIGHT
    from reportlab.platypus import (
        SimpleDocTemplate, Paragraph, Spacer, HRFlowable,
        KeepTogether, Table, TableStyle,
    )
    from reportlab.platypus import PageBreak
    REPORTLAB_AVAILABLE = True
except ImportError:
    REPORTLAB_AVAILABLE = False


# ── Brand colors (reportlab uses 0-1 RGB floats) ──────────────────────────────
_C_BG         = colors.HexColor("#090E1A")
_C_SURFACE    = colors.HexColor("#0D1526")
_C_ACCENT     = colors.HexColor("#7C6FFF")
_C_CYAN       = colors.HexColor("#00D8FF")
_C_TEXT       = colors.HexColor("#E8F4FD")
_C_MUTED      = colors.HexColor("#7FAFD4")
_C_WHITE      = colors.white
_C_DIVIDER    = colors.HexColor("#1E2D4A")

_PAGE_W, _PAGE_H = A4
_LEFT  = 2.2 * cm
_RIGHT = 2.2 * cm


def _build_styles():
    """Return a dict of named ParagraphStyles."""
    base = getSampleStyleSheet()

    def ps(name, **kw) -> ParagraphStyle:
        return ParagraphStyle(name, parent=base["Normal"], **kw)

    return {
        "cover_title": ps(
            "cover_title",
            fontSize=38,
            leading=44,
            textColor=_C_CYAN,
            fontName="Helvetica-Bold",
            alignment=TA_CENTER,
            spaceAfter=4,
        ),
        "cover_sub": ps(
            "cover_sub",
            fontSize=10,
            leading=14,
            textColor=_C_MUTED,
            fontName="Helvetica",
            alignment=TA_CENTER,
            spaceAfter=2,
        ),
        "session_title": ps(
            "session_title",
            fontSize=18,
            leading=24,
            textColor=_C_TEXT,
            fontName="Helvetica-Bold",
            alignment=TA_CENTER,
            spaceBefore=10,
            spaceAfter=4,
        ),
        "meta": ps(
            "meta",
            fontSize=8,
            leading=12,
            textColor=_C_MUTED,
            fontName="Helvetica",
            alignment=TA_CENTER,
            spaceAfter=2,
        ),
        "section_header": ps(
            "section_header",
            fontSize=11,
            leading=15,
            textColor=_C_ACCENT,
            fontName="Helvetica-Bold",
            spaceBefore=14,
            spaceAfter=5,
            leftIndent=0,
        ),
        "body": ps(
            "body",
            fontSize=9.5,
            leading=15,
            textColor=_C_TEXT,
            fontName="Helvetica",
            spaceAfter=3,
        ),
        "transcript": ps(
            "transcript",
            fontSize=8.5,
            leading=13,
            textColor=_C_MUTED,
            fontName="Helvetica",
            spaceAfter=2,
        ),
        "footer": ps(
            "footer",
            fontSize=7.5,
            leading=10,
            textColor=_C_MUTED,
            fontName="Helvetica",
            alignment=TA_CENTER,
        ),
    }


def _hr() -> HRFlowable:
    return HRFlowable(
        width="100%",
        thickness=0.5,
        color=_C_DIVIDER,
        spaceAfter=4,
        spaceBefore=4,
    )


def _accent_hr() -> HRFlowable:
    return HRFlowable(
        width="100%",
        thickness=1.5,
        color=_C_ACCENT,
        spaceAfter=6,
        spaceBefore=2,
    )


def _on_page(canvas, doc):
    """Draw dark background + header stripe + footer on every page."""
    canvas.saveState()

    # Dark background
    canvas.setFillColor(_C_BG)
    canvas.rect(0, 0, _PAGE_W, _PAGE_H, fill=1, stroke=0)

    # Top gradient stripe (solid accent band)
    canvas.setFillColor(_C_ACCENT)
    canvas.rect(0, _PAGE_H - 4, _PAGE_W, 4, fill=1, stroke=0)

    # Footer
    canvas.setFillColor(_C_MUTED)
    canvas.setFont("Helvetica", 7)
    canvas.drawCentredString(
        _PAGE_W / 2,
        1.0 * cm,
        f"LENS — Meeting Intelligence  ·  Page {doc.page}  ·  Generated {datetime.now(timezone.utc).strftime('%Y-%m-%d %H:%M UTC')}",
    )

    canvas.restoreState()


def _safe_text(text: str) -> str:
    """Escape XML special chars for ReportLab Paragraph."""
    if not text:
        return ""
    return (
        text.replace("&", "&amp;")
            .replace("<", "&lt;")
            .replace(">", "&gt;")
    )


def _bullet_lines(text: str, style: ParagraphStyle) -> list:
    """Convert a multi-line string into a list of Paragraph bullets."""
    items = []
    for line in text.strip().splitlines():
        line = line.strip()
        if not line:
            continue
        # Remove common markdown bullet chars
        if line.startswith(("- ", "• ", "* ", "· ")):
            line = line[2:]
        elif line[:2] in ("1.", "2.", "3.", "4.", "5.", "6.", "7.", "8.", "9."):
            line = line[2:].lstrip()
        items.append(Paragraph(f"• &nbsp; {_safe_text(line)}", style))
    return items if items else [Paragraph(_safe_text(text), style)]


def export_to_pdf(result: dict, include_transcript: bool = True) -> bytes:
    """
    Generate a branded PDF from a LENS analysis result dict.

    Parameters
    ----------
    result             : st.session_state.result dict
    include_transcript : whether to append the full transcript

    Returns
    -------
    bytes : raw PDF bytes, ready for st.download_button
    """
    if not REPORTLAB_AVAILABLE:
        raise ImportError(
            "reportlab is not installed. Run: pip install reportlab"
        )

    buf = io.BytesIO()
    doc = SimpleDocTemplate(
        buf,
        pagesize=A4,
        leftMargin=_LEFT,
        rightMargin=_RIGHT,
        topMargin=2.8 * cm,
        bottomMargin=2.2 * cm,
        title=result.get("title", "LENS Meeting Summary"),
        author="LENS — Meeting Intelligence",
    )

    S = _build_styles()
    story = []

    # ── Cover block ─────────────────────────────────────────────────────────
    story.append(Spacer(1, 1.2 * cm))
    story.append(Paragraph("LENS", S["cover_title"]))
    story.append(Paragraph("Meeting Intelligence System", S["cover_sub"]))
    story.append(Spacer(1, 0.3 * cm))
    story.append(_accent_hr())

    # Session title
    title_text = _safe_text(result.get("title", "Meeting Summary"))
    story.append(Paragraph(title_text, S["session_title"]))

    # Meta row
    source = result.get("source", "")
    now_str = datetime.now(timezone.utc).strftime("%B %d, %Y")
    meta_parts = [f"Generated: {now_str}"]
    if source:
        short_src = source if len(source) <= 60 else source[:57] + "…"
        meta_parts.append(f"Source: {_safe_text(short_src)}")
    story.append(Paragraph("  ·  ".join(meta_parts), S["meta"]))
    story.append(Spacer(1, 0.4 * cm))
    story.append(_hr())

    # ── Summary ─────────────────────────────────────────────────────────────
    story.append(Paragraph("📋  Summary", S["section_header"]))
    story.append(_accent_hr())
    summary = result.get("summary", "")
    for para in summary.split("\n\n"):
        para = para.strip()
        if para:
            story.append(Paragraph(_safe_text(para), S["body"]))
            story.append(Spacer(1, 3))

    story.append(Spacer(1, 0.5 * cm))

    # ── Three-column insight table ───────────────────────────────────────────
    col_headers = ["⚡  Action Items", "🔑  Key Decisions", "❓  Open Questions"]
    col_content = [
        result.get("action_items", ""),
        result.get("key_decisions", ""),
        result.get("open_questions", ""),
    ]

    # Build cell content as list of Paragraphs
    header_style = ParagraphStyle(
        "col_hdr",
        fontSize=9,
        leading=12,
        textColor=_C_CYAN,
        fontName="Helvetica-Bold",
    )
    cell_style = ParagraphStyle(
        "col_cell",
        fontSize=8.5,
        leading=13,
        textColor=_C_TEXT,
        fontName="Helvetica",
    )

    def _cell_paras(text: str) -> list:
        items = _bullet_lines(text, cell_style)
        return items if items else [Paragraph("—", cell_style)]

    table_data = [
        [Paragraph(h, header_style) for h in col_headers],
        [_cell_paras(c) for c in col_content],
    ]

    col_w = (_PAGE_W - _LEFT - _RIGHT) / 3
    tbl = Table(table_data, colWidths=[col_w, col_w, col_w], repeatRows=1)
    tbl.setStyle(TableStyle([
        ("BACKGROUND",  (0, 0), (-1, 0), _C_SURFACE),
        ("BACKGROUND",  (0, 1), (-1, 1), _C_BG),
        ("TEXTCOLOR",   (0, 0), (-1, -1), _C_TEXT),
        ("ALIGN",       (0, 0), (-1, -1), "LEFT"),
        ("VALIGN",      (0, 0), (-1, -1), "TOP"),
        ("FONTNAME",    (0, 0), (-1, 0), "Helvetica-Bold"),
        ("FONTSIZE",    (0, 0), (-1, 0), 9),
        ("BOTTOMPADDING", (0, 0), (-1, 0), 8),
        ("TOPPADDING",    (0, 0), (-1, 0), 8),
        ("LEFTPADDING",   (0, 0), (-1, -1), 8),
        ("RIGHTPADDING",  (0, 0), (-1, -1), 8),
        ("TOPPADDING",    (0, 1), (-1, -1), 8),
        ("BOTTOMPADDING", (0, 1), (-1, -1), 10),
        ("GRID",        (0, 0), (-1, -1), 0.4, _C_DIVIDER),
        ("ROWBACKGROUNDS", (0, 0), (-1, -1), [_C_SURFACE, _C_BG]),
        ("LINEBELOW",   (0, 0), (-1, 0), 1.5, _C_ACCENT),
    ]))
    story.append(KeepTogether([tbl]))
    story.append(Spacer(1, 0.6 * cm))

    # ── Full Transcript ──────────────────────────────────────────────────────
    if include_transcript and result.get("transcript"):
        story.append(PageBreak())
        story.append(Paragraph("📝  Full Transcript", S["section_header"]))
        story.append(_accent_hr())
        transcript = result.get("transcript", "")
        for chunk in transcript.split("\n"):
            chunk = chunk.strip()
            if chunk:
                story.append(Paragraph(_safe_text(chunk), S["transcript"]))

    # Build PDF
    doc.build(story, onFirstPage=_on_page, onLaterPages=_on_page)
    return buf.getvalue()
