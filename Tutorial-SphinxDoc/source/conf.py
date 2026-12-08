# -*- coding: utf-8 -*-
#import os

from string import Template

# ---------------- book metadata (single source of truth) ----------------
BOOK_TITLE    = "Your Book Title"
BOOK_SUBTITLE = "A Practical Guide to Technical Publishing"
BOOK_AUTHOR   = "Your Name"
BOOK_EDITION  = "First Edition"
BOOK_RELEASE  = "1.0.0"
BOOK_BUILD    = "December 2026"
BOOK_ISBN     = "978-0-000000-00-0"

project   = BOOK_TITLE
author    = BOOK_AUTHOR
copyright = "2026 " + BOOK_AUTHOR
release   = BOOK_RELEASE
version   = "1.0"
language  = "en"
master_doc = "index"
exclude_patterns = ["_build"]


html_static_path = ["_static"]
numfig = True
numfig_format = {
    'code-block': 'Listing %s',
    'figure': 'Fig. %s',
    'table': 'Table %s'
}

# ---------------- LaTeX / KDP print: 6in x 9in, no bleed ----------------
latex_theme = "manual"
latex_engine = "pdflatex"
latex_show_urls = "footnote"
latex_documents = [(master_doc, "book-kdp-print.tex", BOOK_TITLE, BOOK_AUTHOR, "manual")]

META = dict(
    title=BOOK_TITLE, subtitle=BOOK_SUBTITLE, author=BOOK_AUTHOR,
    edition=BOOK_EDITION, release=BOOK_RELEASE, build=BOOK_BUILD,
    copyright=copyright, isbn=BOOK_ISBN,
)

# ----- title page: title + subtitle + edition/version block -----
TITLE_PAGE = Template(r"""
\hypersetup{pageanchor=false}
\begin{titlepage}
\thispagestyle{empty}
\centering
\vspace*{1.3in}
{\sphinxlogo\par}
\vspace{0.5in}
{\Huge\bfseries $title\par}
\vspace{0.9em}
{\Large\itshape $subtitle\par}
\vfill
{\LARGE $author\par}
\vfill
{\large $edition\par}
\vspace{0.3em}
{\small Version $release\ \textperiodcentered\ $build\par}
\vspace{0.6in}
\end{titlepage}
\setcounter{footnote}{0}
\clearpage
\ifdefined\sphinxbackoftitlepage\sphinxbackoftitlepage\fi
\hypersetup{pageanchor=true}
""").substitute(META)

# ----- back of title page: copyright + disclaimer + revision history -----
REVISIONS = r"""
1.0.0 & 2026-12-04 & Initial public release & Current \\
0.9.0 & 2026-10-15 & Full technical review pass & Draft \\
""".strip()

BACK_OF_TITLE = Template(r"""
\newcommand{\sphinxbackoftitlepage}{%
  \thispagestyle{empty}%
  \begingroup
  \setlength{\parindent}{0pt}%
  \setlength{\parskip}{0.5em}%
  \small
  \vspace*{1.6in}

  {\large\bfseries $title\par}
  {\itshape $subtitle\par}

  \vspace{1.2em}
  Copyright \copyright\ $copyright. All rights reserved.\\[0.4em]
  Edition: $edition \quad Version: $release \quad Build: $build\\[0.3em]
  ISBN-13: $isbn\\[0.3em]
  Published by $author, an independent publisher.

  \vspace{1.4em}
  {\bfseries Disclaimer\par}
  \emph{This is an independent publication. It is not affiliated with, authorized,
  sponsored, or otherwise approved by any organization, company, or product
  mentioned in this book. All trademarks, service marks, and product names are the
  property of their respective owners and are used for identification purposes only,
  without intent to infringe.}

  \emph{This book is provided on an ``as is'' basis, for educational purposes only,
  and without warranty of any kind, express or implied. Neither the author nor the
  publisher assumes any liability for any loss, damage, or injury allegedly arising
  from the use of the information, code samples, or procedures contained herein.
  Readers are responsible for verifying facts, versions, and legal or regulatory
  requirements, and for applying appropriate safety and security practices in their
  own environment.}

  \emph{No part of this publication may be reproduced, distributed, or transmitted in
  any form or by any means, including photocopying, recording, or other electronic
  or mechanical methods, without prior written permission of the publisher, except in
  the case of brief quotations embodied in critical reviews and certain other
  noncommercial uses permitted by copyright law.}

  \vfill
  \newpage

  \thispagestyle{empty}%
  \vspace*{0.8in}
  {\large\bfseries Revision History\par}
  \vspace{0.9em}
  \begin{tabularx}{\textwidth}{@{}l l >{\raggedright\arraybackslash}X l@{}}
  \toprule
  \textbf{Version} & \textbf{Date} & \textbf{Changes} & \textbf{Status} \\
  \midrule
  $revisions
  \bottomrule
  \end{tabularx}
  \endgroup
  \clearpage
}
""").substitute(META, revisions=REVISIONS)

# ---------------- preamble ----------------
PREAMBLE = Template(r"""
\usepackage{geometry}
\geometry{paperwidth=6in,paperheight=9in,inner=0.75in,outer=0.55in,top=0.75in,bottom=0.75in}
\usepackage{microtype}
\usepackage{booktabs}
\usepackage{array}
\usepackage{tabularx}
\usepackage{textcomp}
\usepackage{hyperref}
\hypersetup{colorlinks=true,linkcolor=black,citecolor=black,urlcolor=black,
  pdftitle={$pdftitle},pdfauthor={$pdfauthor},pdfsubject={$subtitle}}
\clubpenalty=10000
\widowpenalty=10000

\usepackage{fancyhdr}
\setlength{\headheight}{14pt}
\pagestyle{fancy}
\fancyhf{}
% twoside模式：LE(偶数页左), RO(奇数页右)
\fancyhead[RO]{\rightmark}
\fancyhead[LE]{\leftmark}
\fancyfoot[C]{\thepage}
\renewcommand{\headrulewidth}{0.4pt}

% Fancyvrb: no black border, compact monospaced code
\renewcommand{\theFancyVerbLine}{\ttfamily\footnotesize\arabic{FancyVerbLine}}

\fvset{fontsize=\footnotesize,fontfamily=tt,
       frame=none,framesep=1pt,
       xleftmargin=0pt,xrightmargin=0pt,baseline=0.85ex}

% Safe patch: only redefine if command exists, avoid undefined error
\ifdefined\sphinxVerbatimCaption
  \renewcommand{\sphinxVerbatimCaption}[1]{%
    \par\noindent\textbf{#1}\par\vspace{2pt}%
  }
\fi
""").substitute(META, pdftitle=BOOK_TITLE, pdfauthor=BOOK_AUTHOR)

latex_elements = {
    "papersize": "",
    "pointsize": "11pt",
    "sphinxsetup": "verbatimwrapslines=true,TitleColor=black,InnerLinkColor=black,OuterLinkColor=black",
    # KDP print book use twoside (remove oneside), openany: chapters can start on any page
    "extraclassoptions": "openany,twoside",
    "maketitle": TITLE_PAGE,
    "preamble": PREAMBLE + BACK_OF_TITLE,
}

# ---------------- EPUB for KDP ebook ----------------
#epub_title      = BOOK_TITLE + ": " + BOOK_SUBTITLE
#epub_author     = BOOK_AUTHOR
#epub_publisher  = BOOK_AUTHOR
#epub_copyright  = copyright
#epub_language   = "en"
#epub_basename   = "book-kdp-ebook"
#epub_identifier = "urn:isbn:" + BOOK_ISBN.replace("-", "")
#epub_scheme     = "ISBN"
#
#epub_css_files = ["css/epub-compact.css"]
#
#epub_theme = "epub"
#epub_theme_options = {}
#epub_cover      = ("_static/cover.jpg", "epub-cover.html")
#epub_show_urls  = "footnote"
#epub_use_index  = True

# ---------------------------------------------------------------------------
# EPUB output
# ---------------------------------------------------------------------------
# Output file name: build/epub/book-kdp-ebook.epub
epub_basename   = "book-kdp-ebook"

# Built-in epub theme: reader-friendly base styling
epub_theme = "epub"

# Metadata: written into content.opf; readers show it on the bookshelf
epub_title = project
epub_author = author
epub_publisher = "TeleAgent"
epub_copyright = copyright
epub_description = (
    "A complete guide to deploying the Counter contract on a local Hardhat "
    "chain and interacting with it through a single-file DApp and MetaMask, "
    "including the contract interface reference."
)

# Unique identifier: keep it stable across versions of the same book,
# otherwise readers treat each release as a new book
#epub_identifier = "urn:isbn:" + BOOK_ISBN.replace("-", "")
#epub_scheme     = "ISBN"
epub_identifier = "urn:uuid:4d9e2c7a-5f31-4b8e-9d1a-6c2f7b3a1e54"
epub_scheme = "urn:uuid"

# Only two heading levels in the TOC: deeper trees crowd Kindle sidebars
epub_tocdepth = 2
# True also renders a per-page TOC at the top of each chapter
epub_tocdup = False
# An index page adds no value in an e-book, skip it
epub_use_index = False
# Raw URLs cannot be followed in e-books, hide them
# epub_show_urls = "no"
epub_show_urls  = "footnote"
# Search is local JavaScript, not EPUB content
epub_exclude_files = ["search.html"]

# Custom stylesheet (relative to _static), loaded after the theme
epub_css_files = ["epub.css"]

# Cover (optional): drop a ~1600x2400 PNG named cover.png next to this file
# and it is picked up automatically on the next build.
epub_cover      = ("_static/cover.jpg", "epub-cover.html")




