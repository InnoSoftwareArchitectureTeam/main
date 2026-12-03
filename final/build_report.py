#!/usr/bin/env python3
"""Generate editable LaTeX and vector figures; compile with Tectonic when requested."""
import argparse
import json
from pathlib import Path
import re
import subprocess
import zipfile

import pymupdf

ROOT = Path(__file__).resolve().parent
STEM = 'InPlan_Architecture_Document'
DATA = json.loads((ROOT / 'content.json').read_text())
FIGURES = ROOT / 'assets' / 'latex'


def tex(text, citations=True):
    replacements = {'\\': r'\textbackslash{}', '&': r'\&', '%': r'\%', '$': r'\$', '#': r'\#', '_': r'\_', '{': r'\{', '}': r'\}', '~': r'\textasciitilde{}', '^': r'\textasciicircum{}', '→': r'\ensuremath{\rightarrow}', '≤': r'\ensuremath{\leq}', '≥': r'\ensuremath{\geq}', '×': r'\ensuremath{\times}', '−': r'\ensuremath{-}', '•': r'\textbullet{}', '§': r'\S{}', '–': '--', '—': '---', '’': "'", '‘': "`", '“': '``', '”': "''"}
    result = ''.join(replacements.get(c, c) for c in text)
    result = result.replace('/', r'/\allowbreak{}')
    result = result.replace('Predecessor', r'Prede\-cessor').replace('Requirement', r'Require\-ment')
    if citations:
        result = re.sub(r'\[(\d+)\]', r'\\cite{ref\1}', result)
    return result


def paragraph(text):
    return tex(text).replace('\n', r'\\ ') + '\n\n'


def vector_figure(block):
    number = re.search(r'Figure (\d+)\.', block['caption']).group(1)
    source = (ROOT / block['src']).resolve()
    target = FIGURES / f'figure-{number}.pdf'
    if source.name == 'class-diagram.svg':
        with pymupdf.open(source.with_suffix('.pdf')) as original, pymupdf.open() as normalized:
            normalized.insert_pdf(original)
            normalized.save(target)
    else:
        with pymupdf.open(source) as image:
            target.write_bytes(image.convert_to_pdf())
    return number, target.relative_to(ROOT).as_posix()


def table(block):
    caption = re.sub(r'^Table \d+\.\s*', '', block['caption'])
    count = len(block['headers'])
    widths = block.get('widths') or [1/count] * count
    columns = ''.join(r'>{\raggedright\arraybackslash}p{\dimexpr ' + f'{w:.4f}' + r'\linewidth-2\tabcolsep\relax}' for w in widths)
    header = ' & '.join(r'\textbf{' + tex(c, False) + '}' for c in block['headers']) + r' \\'
    out = [r'\begingroup', r'\small\setstretch{1.05}', r'\setlength{\tabcolsep}{4pt}', r'\renewcommand{\arraystretch}{1.15}', r'\begin{longtable}{' + columns + '}', r'\caption{' + tex(caption) + r'}\\', r'\toprule', header, r'\midrule', r'\endfirsthead', r'\multicolumn{' + str(count) + r'}{l}{\small\itshape Table \thetable\ (continued)}\\', r'\toprule', header, r'\midrule', r'\endhead', r'\midrule', r'\multicolumn{' + str(count) + r'}{r}{\small\itshape Continued on next page}\\', r'\endfoot', r'\bottomrule', r'\endlastfoot']
    for i, row in enumerate(block['rows']):
        out.append(' & '.join(tex(c).replace('\n', r'\newline ') for c in row) + r' \\')
        if i < len(block['rows']) - 1: out.append(r'\addlinespace[4pt]')
    out += [r'\end{longtable}', r'\endgroup', '']
    return '\n'.join(out)


PREAMBLE = r'''% Generated from content.json. Edit this file directly and compile it, or regenerate from JSON.
\documentclass[12pt,a4paper]{article}
\usepackage[T1]{fontenc}
\usepackage{lmodern}
\usepackage[left=25mm,right=20mm,top=30mm,bottom=25mm]{geometry}
\usepackage{setspace,titlesec,indentfirst}
\usepackage{longtable,booktabs,array}
\usepackage{graphicx,float,pdflscape,caption}
\usepackage{enumitem,needspace,xurl}
\usepackage[colorlinks=true,linkcolor=black,citecolor=blue,urlcolor=blue,bookmarksnumbered=true]{hyperref}
\hypersetup{pdftitle={InPlan System Documentation},pdfauthor={Ivan Filatov; Amir Gabdullin; Andrey Novikov; Albert Arseglov}}
\onehalfspacing
\setlength{\parindent}{12.5mm}
\setlength{\parskip}{0pt}
\setlength{\emergencystretch}{2em}
\widowpenalty=10000
\clubpenalty=10000
\brokenpenalty=10000
\raggedbottom
\pagestyle{plain}
\titleformat{\section}{\centering\normalfont\LARGE}{\Roman{section}}{1em}{}
\titleformat{\subsection}{\normalfont\small\itshape}{\Alph{subsection}.}{1em}{}
\titlespacing*{\section}{0pt}{0pt}{18pt}
\titlespacing*{\subsection}{0pt}{14pt}{8pt}
\captionsetup{font=small,labelfont=normalfont,labelsep=colon,justification=centering}
\renewcommand{\thetable}{\Roman{table}}
\setlist[itemize]{leftmargin=7mm,itemsep=3pt,topsep=5pt}
\setlength{\LTpre}{8pt}
\setlength{\LTpost}{10pt}
\setcounter{tocdepth}{2}
\AtBeginDvi{\special{pdf:minorversion 7}}
\begin{document}
\hypersetup{pageanchor=false}
\begin{titlepage}
\centering
\vspace*{0.26\textheight}
{\LARGE InPlan System Documentation\par}
\vspace{16mm}
{\large Ivan Filatov, Amir Gabdullin\par
Andrey Novikov, Albert Arseglov\par}
\vspace{8mm}
{\large\itshape Innopolis University\par}
\vspace{13mm}
{\large December 3, 2026\par}
\end{titlepage}
\pagenumbering{arabic}
\hypersetup{pageanchor=true}
\tableofcontents
\clearpage
'''


def generate():
    FIGURES.mkdir(parents=True, exist_ok=True)
    out = [PREAMBLE]
    appendix = False
    for page in DATA['pages'][2:]:
        title = page['title']
        if title == 'References':
            out += [r'\clearpage', r'\phantomsection', r'\addcontentsline{toc}{section}{References}', r'\begin{thebibliography}{99}']
            for b in page['blocks']:
                if b['type'] == 'reference':
                    desc = tex(b['text'], False)
                    out.append(r'\bibitem{ref' + b['id'] + '} ' + desc)
                    if b['url']: out.append(r'\url{' + b['url'] + '}.')
            out += [r'\end{thebibliography}']
            continue
        is_sub = bool(re.match(r'^\d+\.\d+ ', title))
        landscape_page = page.get('layout') == 'a3landscape'
        if title.startswith('Appendix '):
            out += [r'\clearpage', r'\singlespacing']
            if not appendix:
                out += [r'\clearpage', r'\appendix', r'\titleformat{\section}{\centering\normalfont\LARGE}{Appendix \Alph{section}}{1em}{}']
                appendix = True
            heading = re.sub(r'^Appendix [A-Z]\. ', '', title)
        else:
            heading = re.sub(r'^\d+(?:\.\d+)?\.?(?:\s+)', '', title)
        if title.startswith('7. Architecture:'):
            out += [r'\setstretch{1.15}']
        elif title.startswith('8. Implementation'):
            out += [r'\onehalfspacing']
        if landscape_page:
            out += [r'\clearpage', r'\begin{landscape}', r'\subsection{' + tex(heading) + '}']
        elif is_sub:
            out += [r'\Needspace{5\baselineskip}', r'\subsection{' + tex(heading) + '}']
        else:
            out += [r'\Needspace{10\baselineskip}', r'\vspace{16pt}', r'\section{' + tex(heading) + '}']
        after_landscape = []
        for b in page['blocks']:
            typ = b['type']
            if typ == 'p':
                target = after_landscape if landscape_page else out
                target.append(paragraph(b['text']))
            elif typ == 'h':
                subheading = re.sub(r'^(?:\d+(?:\.\d+)?|[A-Z]\.\d+)\.?\s+', '', b['text'])
                out.append(r'\subsection{' + tex(subheading) + '}')
            elif typ == 'bullets':
                out += [r'\begin{itemize}'] + [r'\item ' + tex(x) for x in b['items']] + [r'\end{itemize}']
            elif typ == 'table':out.append(table(b))
            elif typ == 'figure':
                num, path = vector_figure(b)
                caption = re.sub(r'^Figure \d+\.\s*', '', b['caption'])
                limit = {'5': 210, '6': 190}.get(num, min(b.get('height', 360), 420))
                maxheight = '125mm' if landscape_page else str(limit) + 'pt'
                out += [r'\begin{figure}[H]',r'\centering',r'\includegraphics[width=\linewidth,height=' + maxheight + r',keepaspectratio]{' + path + '}',r'\caption{' + tex(caption) + r'}\label{fig:' + num + '}',r'\end{figure}']
            else:raise ValueError(typ)
        if landscape_page:
            out += [r'\end{landscape}', r'\clearpage'] + after_landscape
    out.append(r'\end{document}')
    tex_path = ROOT / (STEM + '.tex')
    tex_path.write_text('\n'.join(out) + '\n')
    return tex_path


def bundle(tex_path):
    with zipfile.ZipFile(ROOT / 'InPlan_LaTeX_Source.zip', 'w', compression=zipfile.ZIP_DEFLATED) as z:
        z.write(tex_path, tex_path.name)
        for path in sorted(FIGURES.glob('*.pdf')): z.write(path, path.relative_to(ROOT).as_posix())


if __name__ == '__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--tectonic', help='Path to Tectonic; omit to generate sources only.')
    args=parser.parse_args()
    tex_path=generate()
    if args.tectonic:
        subprocess.run([args.tectonic, '--keep-logs', '--keep-intermediates', tex_path.name],cwd=ROOT,check=True)
    bundle(tex_path)
    print('LaTeX source and figure bundle generated:',tex_path)
