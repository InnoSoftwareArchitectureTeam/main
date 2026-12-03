#!/usr/bin/env python3
"""Build the PDF and editable DOCX from content.json and repository diagrams."""
from pathlib import Path
import hashlib
import json
from xml.sax.saxutils import escape

import pymupdf
from PIL import Image as PILImage
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY, TA_LEFT
from reportlab.lib.pagesizes import A4, A3, landscape
from reportlab.lib.styles import ParagraphStyle
from reportlab.pdfgen import canvas
from reportlab.platypus import Paragraph, Table, TableStyle, Image, Spacer
from docx import Document
from docx.enum.section import WD_SECTION_START, WD_ORIENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Inches, Pt, RGBColor

ROOT = Path(__file__).resolve().parent
DATA = json.loads((ROOT / 'content.json').read_text())
OUT = ROOT / 'InPlan_Architecture_Document'
CACHE = ROOT / '.render'
CACHE.mkdir(exist_ok=True)
MARGIN = 48
STYLES = {
    'body': ParagraphStyle('body', fontName='Times-Roman', fontSize=10.6, leading=14, spaceAfter=8, alignment=TA_JUSTIFY),
    'heading': ParagraphStyle('heading', fontName='Times-Bold', fontSize=12, leading=16, spaceAfter=8),
    'title': ParagraphStyle('title', fontName='Times-Bold', fontSize=19, leading=23, spaceAfter=15),
    'cell': ParagraphStyle('cell', fontName='Times-Roman', fontSize=9.2, leading=11.6),
    'cellhead': ParagraphStyle('cellhead', fontName='Times-Bold', fontSize=9.2, leading=11.6),
    'caption': ParagraphStyle('caption', fontName='Times-Italic', fontSize=9.5, leading=12, spaceAfter=7),
    'ref': ParagraphStyle('ref', fontName='Times-Roman', fontSize=9.6, leading=12.4, spaceAfter=7, splitLongWords=True),
}

def para(text, kind='body'):
    return Paragraph(escape(text).replace('\n', '<br/>'), STYLES[kind])


def raster(src):
    path = (ROOT / src).resolve()
    name = hashlib.sha256(path.read_bytes()).hexdigest()[:16] + '.png'
    target = CACHE / name
    if not target.exists():
        doc = pymupdf.open(path)
        doc[0].get_pixmap(matrix=pymupdf.Matrix(2.2, 2.2), alpha=False).save(target)
    return target


def image_size(block, width):
    path = raster(block['src'])
    with PILImage.open(path) as im:
        w, h = im.size
    scale = min(width / w, block.get('height', 360) / h)
    return path, w * scale, h * scale


def toc_rows():
    return [[page['title'], str(i)] for i, page in enumerate(DATA['pages'], 1) if i > 2]


def pdf_blocks(blocks, width):
    items = []
    for b in blocks:
        typ = b['type']
        if typ == 'p': items.append(para(b['text']))
        elif typ == 'h': items.append(para(b['text'], 'heading'))
        elif typ == 'bullets':
            for text in b['items']: items.append(para('• ' + text))
        elif typ in ('table', 'toc'):
            if typ == 'table':
                items.append(para(b['caption'], 'caption'))
                rows = [[para(x, 'cellhead') for x in b['headers']]] + [[para(x, 'cell') for x in row] for row in b['rows']]
                fractions = b.get('widths') or [1 / len(b['headers'])] * len(b['headers'])
            else:
                rows = [[Paragraph('<link href="#page-' + row[1] + '">' + escape(row[0]) + '</link>', STYLES['cell']), para(row[1], 'cell')] for row in toc_rows()]
                fractions = [.9, .1]
            table = Table(rows, colWidths=[width * x for x in fractions], hAlign='LEFT')
            rules = [('VALIGN', (0, 0), (-1, -1), 'TOP'), ('LEFTPADDING', (0, 0), (-1, -1), 5), ('RIGHTPADDING', (0, 0), (-1, -1), 5), ('TOPPADDING', (0, 0), (-1, -1), 5), ('BOTTOMPADDING', (0, 0), (-1, -1), 5)]
            if typ == 'table':
                rules += [('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#edf0f3')), ('LINEABOVE', (0, 0), (-1, 0), .7, colors.black), ('LINEBELOW', (0, 0), (-1, 0), .5, colors.black), ('LINEBELOW', (0, 1), (-1, -1), .25, colors.HexColor('#bdc4cc'))]
            else: rules += [('ALIGN', (1, 0), (1, -1), 'RIGHT')]
            table.setStyle(TableStyle(rules))
            items += [table, Spacer(1, 10)]
        elif typ == 'figure':
            path, w, h = image_size(b, width)
            im = Image(str(path), width=w, height=h)
            im.hAlign = 'CENTER'
            items += [im, Spacer(1, 5), para(b['caption'], 'caption')]
        elif typ == 'reference':
            text = '[' + b['id'] + '] ' + b['text']
            if b['url']:
                text = escape(text) + '<br/><link href="' + escape(b['url']) + '" color="#164d7a">' + escape(b['url']) + '</link>'
                items.append(Paragraph(text, STYLES['ref']))
            else: items.append(para(text, 'ref'))
        else: raise ValueError(typ)
    return items


def build_pdf():
    pdf = canvas.Canvas(str(OUT.with_suffix('.pdf')), pagesize=A4)
    pdf.setTitle(DATA['title'])
    pdf.setAuthor('; '.join(DATA['authors']))
    metrics = []
    for n, page in enumerate(DATA['pages'], 1):
        size = landscape(A3) if page.get('layout') == 'a3landscape' else A4
        pdf.setPageSize(size)
        pdf.bookmarkPage('page-' + str(n))
        pdf.addOutlineEntry(page['title'], 'page-' + str(n), level=0)
        width, height = size
        if page.get('kind') == 'cover':
            y = height - 170
            for i, text in enumerate([page['title']] + [b['text'] for b in page['blocks']]):
                sty = ParagraphStyle('cover', fontName='Times-Bold' if i < 2 else 'Times-Roman', fontSize=30 if i == 0 else (18 if i == 1 else 12), leading=36 if i == 0 else (23 if i == 1 else 17), alignment=TA_CENTER)
                obj = Paragraph(escape(text).replace('\n', '<br/>'), sty)
                _, h = obj.wrap(width - 120, height)
                obj.drawOn(pdf, 60, y - h)
                y -= h + (25 if i < 4 else 20)
            pdf.showPage()
            continue
        pdf.setFont('Times-Italic', 9)
        pdf.setFillColor(colors.HexColor('#555555'))
        pdf.drawString(MARGIN, height - 30, 'InPlan • Software Architecture')
        pdf.drawRightString(width - MARGIN, height - 30, '3 December 2026')
        pdf.setFillColor(colors.black)
        y = height - 54
        items = [para(page['title'], 'title')] + pdf_blocks(page['blocks'], width - 2 * MARGIN)
        for item in items:
            w, h = item.wrap(width - 2 * MARGIN, 10000)
            space = getattr(item, 'spaceAfter', 0)
            if y - h < MARGIN:
                raise ValueError(f'Page {n} ({page["title"]}) overflows by {MARGIN - (y-h):.1f} pt at {type(item).__name__}')
            x = MARGIN
            if getattr(item, 'hAlign', None) == 'CENTER': x = (width - w) / 2
            item.drawOn(pdf, x, y - h)
            y -= h + space
        pdf.setFont('Times-Roman', 10)
        pdf.drawCentredString(width / 2, 25, str(n))
        metrics.append({'page': n, 'title': page['title'], 'remaining_bottom_space_pt': round(y - MARGIN, 2)})
        pdf.showPage()
    pdf.save()
    (CACHE / 'layout.json').write_text(json.dumps(metrics, indent=2) + '\n')


def keep_row(row):
    props = row._tr.get_or_add_trPr()
    props.append(OxmlElement('w:cantSplit'))


def set_section(section, landscape_page=False):
    w, h = landscape(A3) if landscape_page else A4
    section.orientation = WD_ORIENT.LANDSCAPE if landscape_page else WD_ORIENT.PORTRAIT
    section.page_width = Pt(w)
    section.page_height = Pt(h)
    section.top_margin = Pt(48)
    section.bottom_margin = Pt(48)
    section.left_margin = Pt(MARGIN)
    section.right_margin = Pt(MARGIN)
    section.header_distance = Pt(23)
    section.footer_distance = Pt(22)


def hyperlink(paragraph, url, label):
    from docx.opc.constants import RELATIONSHIP_TYPE as RT
    rel = paragraph.part.relate_to(url, RT.HYPERLINK, is_external=True)
    el = OxmlElement('w:hyperlink'); el.set(qn('r:id'), rel)
    run = OxmlElement('w:r'); props = OxmlElement('w:rPr')
    color = OxmlElement('w:color'); color.set(qn('w:val'), '164D7A'); props.append(color)
    run.append(props); text = OxmlElement('w:t'); text.text = label; run.append(text); el.append(run); paragraph._p.append(el)


def build_docx():
    doc = Document()
    doc.core_properties.title = DATA['title']
    doc.core_properties.author = '; '.join(DATA['authors'])
    normal = doc.styles['Normal']; normal.font.name = 'Times New Roman'; normal.font.size = Pt(10.6)
    normal.paragraph_format.space_after = Pt(8); normal.paragraph_format.line_spacing = Pt(14)
    for name, size in [('Title', 30), ('Heading 1', 19), ('Heading 2', 12)]:
        doc.styles[name].font.name = 'Times New Roman'; doc.styles[name].font.size = Pt(size); doc.styles[name].font.color.rgb = RGBColor(0, 0, 0)
    set_section(doc.sections[0])
    doc.sections[0].different_first_page_header_footer = True
    header = doc.sections[0].header.paragraphs[0]
    header.text = 'InPlan • Software Architecture'; header.runs[0].font.size = Pt(9)
    footer = doc.sections[0].footer.paragraphs[0]; footer.alignment = WD_ALIGN_PARAGRAPH.CENTER
    fld = OxmlElement('w:fldSimple'); fld.set(qn('w:instr'), 'PAGE'); footer._p.append(fld)
    prev_layout = False
    for n, page in enumerate(DATA['pages'], 1):
        is_landscape = page.get('layout') == 'a3landscape'
        if n > 1:
            if is_landscape != prev_layout:
                sec = doc.add_section(WD_SECTION_START.NEW_PAGE)
                set_section(sec, is_landscape)
                sec.different_first_page_header_footer = False
            else: doc.add_page_break()
        prev_layout = is_landscape
        width = (landscape(A3)[0] if is_landscape else A4[0]) - 2 * MARGIN
        if page.get('kind') == 'cover':
            doc.add_paragraph().paragraph_format.space_after = Pt(80)
            title = doc.add_paragraph(page['title'], 'Title'); title.alignment = WD_ALIGN_PARAGRAPH.CENTER
            for i, block in enumerate(page['blocks']):
                par = doc.add_paragraph(block['text']); par.alignment = WD_ALIGN_PARAGRAPH.CENTER
                par.paragraph_format.space_after = Pt(24)
                if i == 0:
                    for run in par.runs: run.font.size = Pt(18)
            continue
        doc.add_heading(page['title'], 1)
        for block in page['blocks']:
            typ = block['type']
            if typ == 'p':
                par=doc.add_paragraph(block['text']); par.alignment=WD_ALIGN_PARAGRAPH.JUSTIFY
            elif typ == 'h': doc.add_heading(block['text'], 2)
            elif typ == 'bullets':
                for text in block['items']: doc.add_paragraph(text, 'List Bullet')
            elif typ in ('table', 'toc'):
                if typ == 'table':
                    cp = doc.add_paragraph(block['caption']); cp.runs[0].italic = True; cp.runs[0].font.size = Pt(9.5)
                    rows = [block['headers']] + block['rows']
                    fractions = block.get('widths') or [1/len(rows[0])] * len(rows[0])
                else:
                    rows = toc_rows(); fractions = [.9, .1]
                table=doc.add_table(rows=0, cols=len(rows[0])); table.autofit=False
                for col, fraction in zip(table.columns, fractions): col.width=Pt(width*fraction)
                for ri, data in enumerate(rows):
                    row=table.add_row(); keep_row(row)
                    for ci, value in enumerate(data):
                        cell=row.cells[ci]; cell.width=Pt(width*fractions[ci]); cell.text=value
                        for par in cell.paragraphs:
                            par.paragraph_format.space_after=Pt(3)
                            par.paragraph_format.space_before=Pt(3)
                            par.paragraph_format.line_spacing=Pt(11.6)
                            for run in par.runs:
                                run.font.size=Pt(9.2)
                                if ri==0 and typ=='table': run.bold=True
                        if ri==0 and typ=='table':
                            shade=OxmlElement('w:shd'); shade.set(qn('w:fill'),'EDF0F3'); cell._tc.get_or_add_tcPr().append(shade)
                    if ri==0 and typ=='table': row._tr.get_or_add_trPr().append(OxmlElement('w:tblHeader'))
                doc.add_paragraph().paragraph_format.space_after=Pt(2)
            elif typ=='figure':
                path,w,h=image_size(block,width)
                par=doc.add_paragraph(); par.alignment=WD_ALIGN_PARAGRAPH.CENTER
                par.add_run().add_picture(str(path),width=Pt(w),height=Pt(h))
                par=doc.add_paragraph(block['caption']); par.runs[0].italic=True; par.runs[0].font.size=Pt(9.5)
            elif typ=='reference':
                par=doc.add_paragraph('['+block['id']+'] '+block['text'])
                for run in par.runs: run.font.size=Pt(9.6)
                if block['url']:
                    par.add_run('\n'); hyperlink(par,block['url'],block['url'])
            else: raise ValueError(typ)
    doc.save(OUT.with_suffix('.docx'))

if __name__ == '__main__':
    build_pdf()
    build_docx()
    print(f'Built {len(DATA["pages"])}-page PDF and editable DOCX in {ROOT}')
