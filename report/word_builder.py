"""
report/word_builder.py
Генератор отчёта .docx по findings.json.

Зависимости: python-docx.
Использование:
    python word_builder.py findings.json report.docx
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

from docx import Document
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.shared import Pt, Cm


def _style(doc: Document) -> None:
    style = doc.styles["Normal"]
    style.font.name = "Times New Roman"
    style.font.size = Pt(11)


def _title(doc: Document, meta: dict) -> None:
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run("ОТЧЁТ О ПРОВЕРКЕ ПРОЕКТНОЙ ДОКУМЕНТАЦИИ")
    run.bold = True
    run.font.size = Pt(14)

    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.add_run(
        f"Объект: {meta.get('object_name', '—')}   |   "
        f"Шифр: {meta.get('project_code', '—')}   |   "
        f"Разделы: {', '.join(meta.get('sections', [])) or '—'}   |   "
        f"Дата: {meta.get('date', '—')}   |   "
        f"Версия: {meta.get('version', '—')}"
    )
    doc.add_paragraph()


def _summary(doc: Document, summary: dict) -> None:
    p = doc.add_paragraph()
    p.add_run("1. Сводка").bold = True

    doc.add_paragraph(
        f"Проверено листов: {summary.get('sheets_checked', 0)}. "
        f"Критических: {summary.get('critical', 0)}, "
        f"предупреждений: {summary.get('warning', 0)}, "
        f"информационных: {summary.get('info', 0)}."
    )

    risks = summary.get("key_risks") or []
    if risks:
        p = doc.add_paragraph()
        p.add_run("Ключевые риски:").italic = True
        for r in risks:
            doc.add_paragraph(f"• {r}", style="List Bullet")

    doc.add_paragraph()


def _findings_table(doc: Document, findings: list[dict]) -> None:
    p = doc.add_paragraph()
    p.add_run("2. Замечания").bold = True

    if not findings:
        doc.add_paragraph("Замечаний нет.")
        doc.add_paragraph()
        return

    table = doc.add_table(rows=1, cols=5)
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.style = "Light Grid Accent 1"

    headers = ["№", "Лист", "Что не так", "Норма (обозначение, название, пункт)", "Что сделать"]
    widths = [Cm(1), Cm(2), Cm(6), Cm(5), Cm(4)]

    hdr = table.rows[0].cells
    for i, h in enumerate(headers):
        hdr[i].text = h
        for paragraph in hdr[i].paragraphs:
            for run in paragraph.runs:
                run.bold = True
            paragraph.runs[0].font.size = Pt(10)

    for i, f in enumerate(findings, start=1):
        cells = table.add_row().cells
        norm = f.get("norm_reference") or {}
        norm_text = "—"
        if norm:
            parts = [norm.get("code", ""), norm.get("title", ""), norm.get("clause", "")]
            norm_text = ", ".join([x for x in parts if x])
        cells[0].text = str(i)
        cells[1].text = str(f.get("sheet", "—"))
        cells[2].text = f"{f.get('element', '')}: {f.get('message', '')}".strip(": ")
        cells[3].text = norm_text
        cells[4].text = f.get("recommendation", "—")

        for c_idx, cell in enumerate(cells):
            for paragraph in cell.paragraphs:
                for run in paragraph.runs:
                    run.font.size = Pt(9)
            cell.width = widths[c_idx]

    doc.add_paragraph()


def _not_found(doc: Document, not_found: list[dict]) -> None:
    p = doc.add_paragraph()
    p.add_run("3. Информационно: «не обнаружено»").bold = True
    if not not_found:
        doc.add_paragraph("—")
    else:
        for item in not_found:
            doc.add_paragraph(
                f"• {item.get('system', '—')}: {item.get('note', '')}".strip(": "),
                style="List Bullet",
            )
    doc.add_paragraph()


def _crossrefs(doc: Document, crossrefs: list[dict]) -> None:
    p = doc.add_paragraph()
    p.add_run("4. Кросс-листовые ссылки (только разрывы)").bold = True

    broken = [c for c in crossrefs if c.get("status") != "ok"]
    if not broken:
        doc.add_paragraph("Разрывов не обнаружено.")
    else:
        table = doc.add_table(rows=1, cols=4)
        table.style = "Light Grid Accent 1"
        hdr = table.rows[0].cells
        for i, h in enumerate(["Откуда", "Куда", "Статус", "Примечание"]):
            hdr[i].text = h
            for r in hdr[i].paragraphs[0].runs:
                r.bold = True
        for c in broken:
            cells = table.add_row().cells
            cells[0].text = c.get("from", "—")
            cells[1].text = c.get("to", "—")
            cells[2].text = c.get("status", "—")
            cells[3].text = c.get("note", "—")
    doc.add_paragraph()


def _ar_kr(doc: Document, matrix: list[dict]) -> None:
    p = doc.add_paragraph()
    p.add_run("5. Кросс-раздел АР ↔ КР (только несоответствия)").bold = True

    bad = [m for m in matrix if m.get("status") != "done"]
    if not bad:
        doc.add_paragraph("Все элементы АР проработаны в КР.")
    else:
        table = doc.add_table(rows=1, cols=3)
        table.style = "Light Grid Accent 1"
        hdr = table.rows[0].cells
        for i, h in enumerate(["Элемент АР", "Статус", "Примечание"]):
            hdr[i].text = h
            for r in hdr[i].paragraphs[0].runs:
                r.bold = True
        for m in bad:
            cells = table.add_row().cells
            cells[0].text = m.get("element", "—")
            cells[1].text = m.get("status", "—")
            cells[2].text = m.get("note", "—")
    doc.add_paragraph()


def build(input_path: str, output_path: str) -> None:
    data = json.loads(Path(input_path).read_text(encoding="utf-8"))
    doc = Document()
    _style(doc)
    _title(doc, data.get("meta", {}))
    _summary(doc, data.get("summary", {}))
    _findings_table(doc, data.get("findings", []))
    _not_found(doc, data.get("not_found", []))
    _crossrefs(doc, data.get("crossrefs", []))
    _ar_kr(doc, data.get("ar_kr_matrix", []))
    doc.save(output_path)


if __name__ == "__main__":
    if len(sys.argv) != 3:
        print("Usage: python word_builder.py findings.json report.docx")
        sys.exit(1)
    build(sys.argv[1], sys.argv[2])
    print(f"OK: {sys.argv[2]}")
