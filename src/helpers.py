"""Reusable HTML component builders & Dart/YAML/JSON syntax highlighter for BUKU AJAR FLUTTER PERMATA."""

import html
import os
import re

ROOT_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))

_DART_KW = {
    "void", "var", "final", "const", "late", "dynamic", "required",
    "return", "if", "else", "for", "while", "do", "switch", "case", "default",
    "break", "continue", "in", "class", "extends", "implements", "with",
    "abstract", "import", "package", "super", "this", "new", "async", "await",
    "try", "catch", "finally", "throw", "true", "false", "null", "is", "as",
    "static", "get", "set", "enum", "typedef",
}

_DART_BUILTINS = {
    "String", "int", "double", "bool", "num", "List", "Map", "Set", "Object",
    "Future", "Stream", "Duration", "Key", "Widget", "BuildContext", "State",
    "StatelessWidget", "StatefulWidget", "MaterialApp", "Scaffold", "AppBar",
    "Center", "Column", "Row", "Container", "Padding", "SizedBox", "Card",
    "ListTile", "Divider", "Expanded", "Flexible", "Spacer", "Stack", "Positioned",
    "Text", "TextStyle", "FontWeight", "CircleAvatar", "Icon", "Icons",
    "IconButton", "ElevatedButton", "OutlinedButton", "TextButton", "FloatingActionButton",
    "TextField", "TextFormField", "TextEditingController", "InputDecoration",
    "OutlineInputBorder", "Form", "GlobalKey", "FormState", "Checkbox", "Switch",
    "DropdownButton", "DropdownMenuItem", "ListView", "GridView",
    "SliverGridDelegateWithFixedCrossAxisCount", "SingleChildScrollView",
    "BoxDecoration", "Border", "BorderRadius", "EdgeInsets", "Colors", "Color",
    "ColorScheme", "ThemeData", "Theme", "ThemeMode", "MediaQuery", "LayoutBuilder",
    "Navigator", "MaterialPageRoute", "AnimatedContainer", "Curves", "Hero",
    "FutureBuilder", "ConnectionState", "CircularProgressIndicator", "Image",
    "MainAxisAlignment", "CrossAxisAlignment", "MainAxisSize", "BoxShadow",
    "RoundedRectangleBorder", "ScaffoldMessenger", "SnackBar", "SharedPreferences",
    "DateTime", "Uri",
}

_DART_TOKEN_RE = re.compile(
    r"(/\*[\s\S]*?\*/|//[^\n]*)"
    r"|(\"(?:\\.|[^\"\\])*\"|'(?:\\.|[^'\\])*')"
    r"|(@[a-zA-Z_][a-zA-Z0-9_]*)"
    r"|(\b0x[0-9a-fA-F]+\b|\b\d+(?:\.\d+)?\b)"
    r"|(\b[a-zA-Z_][a-zA-Z0-9_]*\b(?=\s*:))"
    r"|(\b[a-zA-Z_][a-zA-Z0-9_]*\b)"
)

_YAML_TOKEN_RE = re.compile(
    r"(#[^\n]*)"
    r"|(\"(?:\\.|[^\"\\])*\"|'(?:\\.|[^'\\])*')"
    r"|(^[ \t]*[a-zA-Z0-9_-]+(?=\s*:))"
    r"|(\b\d+(?:\.\d+)*\b)",
    re.MULTILINE,
)


def _span(cls: str, text: str) -> str:
    return f'<span class="{cls}">{html.escape(text)}</span>'


def _highlight_tokens(text: str, regex: re.Pattern, classify) -> str:
    out = []
    pos = 0
    for m in regex.finditer(text):
        if m.start() > pos:
            out.append(html.escape(text[pos:m.start()]))
        out.append(classify(m))
        pos = m.end()
    if pos < len(text):
        out.append(html.escape(text[pos:]))
    return "".join(out)


def _highlight_dart(chunk: str) -> str:
    def classify(m):
        if m.group(1):
            return _span("syn-com", m.group(1))
        if m.group(2):
            return _span("syn-str", m.group(2))
        if m.group(3):
            return _span("syn-ann", m.group(3))
        if m.group(4):
            return _span("syn-num", m.group(4))
        if m.group(5):
            return _span("syn-var", m.group(5))
        if m.group(6):
            w = m.group(6)
            if w in _DART_KW:
                return _span("syn-kw", w)
            if w in _DART_BUILTINS or (w[0].isupper() and any(c.islower() for c in w)):
                return _span("syn-cls", w)
            return html.escape(w)
        return html.escape(m.group(0))

    return _highlight_tokens(chunk, _DART_TOKEN_RE, classify)


def _highlight_yaml(chunk: str) -> str:
    def classify(m):
        if m.group(1):
            return _span("syn-com", m.group(1))
        if m.group(2):
            return _span("syn-str", m.group(2))
        if m.group(3):
            return _span("syn-var", m.group(3))
        if m.group(4):
            return _span("syn-num", m.group(4))
        return html.escape(m.group(0))

    return _highlight_tokens(chunk, _YAML_TOKEN_RE, classify)


def highlight_code(code: str, label: str = "") -> str:
    """Apply clean light-theme VS Code syntax coloring without wrapping card."""
    src = code.strip()
    if label.startswith("YAML:") or label.startswith("JSON:"):
        return _highlight_yaml(src)
    return _highlight_dart(src)


def chapter_open(num: int, title: str, intro_paragraphs: list[str]) -> str:
    toc_id = f"bab-{num}"
    badge_src = "../assets/original/chapter_box.png"
    intro_html = "\n".join(f"<p>{p}</p>" for p in intro_paragraphs)
    return f"""
<section class="chapter" id="{toc_id}">
  <div class="chapter-opener" data-toc="{toc_id}">
    <div class="bab-badge">
      <img src="{badge_src}" alt="BAB {num}">
      <div class="bab-badge-text">BAB {num}</div>
    </div>
    <h1 class="chapter-title">{title}</h1>
  </div>
  {intro_html}
"""


def chapter_close() -> str:
    return "</section>\n"


def sec(sec_id: str, title: str) -> str:
    return f'<h2 id="{sec_id}" data-toc="{sec_id}">{title}</h2>\n'


def def_alinea(paragraphs: list[str]) -> str:
    """Render clean prose paragraph (alinea) definitions without any bold tags or left borders."""
    for p in paragraphs:
        if "<b>" in p or "<strong>" in p:
            raise ValueError(f"Definition must not contain bold tags: {p[:80]}")
    return "\n".join(f'<p class="def-alinea">{p}</p>' for p in paragraphs) + "\n"


def callout(kind: str, title: str, body_html: str) -> str:
    return f"""<div class="callout callout-{kind}">
  <div class="callout-title">{title}</div>
  <p>{body_html}</p>
</div>\n"""


def code_box(label: str, code: str, output_note: str = "", allow_break: bool = False) -> str:
    cls = "code-wrap allow-break" if allow_break else "code-wrap"
    out_html = f'<div class="output-note"><b>Keluaran / Penjelasan:</b> {output_note}</div>' if output_note else ""
    return f"""<div class="{cls}">
  <div class="code-caption">{label}</div>
  <pre class="code-block">{highlight_code(code, label)}</pre>
  {out_html}
</div>\n"""


def term_box(label: str, cmd: str, output_note: str = "") -> str:
    out_html = f'<div class="output-note"><b>Catatan:</b> {output_note}</div>' if output_note else ""
    return f"""<div class="code-wrap">
  <div class="code-caption">{label}</div>
  <pre class="term-block">{html.escape(cmd.strip())}</pre>
  {out_html}
</div>\n"""


def table_box(headers: list[str], rows: list[list[str]], col_widths: list[str] | None = None) -> str:
    ths = []
    for i, h in enumerate(headers):
        w = f' style="width:{col_widths[i]}"' if col_widths and i < len(col_widths) else ""
        ths.append(f"<th{w}>{h}</th>")
    trs = []
    for row in rows:
        tds = "".join(f"<td>{cell}</td>" for cell in row)
        trs.append(f"<tr>{tds}</tr>")
    return f"""<table class="book-table">
  <thead><tr>{''.join(ths)}</tr></thead>
  <tbody>{''.join(trs)}</tbody>
</table>\n"""


def orig_fig(filename: str, caption: str, from_screenshots: bool = False, max_h: str = "") -> str:
    folder = "screenshots" if from_screenshots else "original"
    style = f' style="max-height:{max_h}"' if max_h else ""
    return f"""<div class="figure-block">
  <img class="orig-img" src="../assets/{folder}/{filename}" alt="{html.escape(caption)}"{style}>
  <div class="figure-caption">{caption}</div>
</div>\n"""


def illus_fig(filename: str, caption: str, max_h: str = "") -> str:
    style = f' style="max-height:{max_h}"' if max_h else ""
    return f"""<div class="figure-block">
  <img class="illus-img" src="../assets/illustrations/{filename}" alt="{html.escape(caption)}"{style}>
  <div class="figure-caption">{caption}</div>
</div>\n"""


def ss_fig(filename: str, caption: str, max_h: str = "") -> str:
    style = f' style="max-height:{max_h}"' if max_h else ""
    return f"""<div class="figure-block">
  <img class="ss-img" src="../assets/screenshots/{filename}" alt="{html.escape(caption)}"{style}>
  <div class="figure-caption">{caption}</div>
</div>\n"""


def diag_fig(title: str, body_html: str, caption: str) -> str:
    return f"""<div class="figure-block">
  <div class="diagram-card">
    <div class="diagram-hdr">{title}</div>
    <div class="diagram-body">
      {body_html}
    </div>
  </div>
  <div class="figure-caption">{caption}</div>
</div>\n"""


def ringkasan_bab(num: int, points: list[str]) -> str:
    toc_id = f"ringkasan-{num}"
    items = "\n".join(f"<li>{p}</li>" for p in points)
    return f"""<h3 class="summary-heading" id="{toc_id}" data-toc="{toc_id}">Ringkasan Bab {num}</h3>
<ol>
{items}
</ol>\n"""


def latihan_bab(num: int, items: list[str], mini_project: str = "") -> str:
    toc_id = f"latihan-{num}"
    lis = "\n".join(f"<li>{it}</li>" for it in items)
    mp_html = (
        f'<div class="callout callout-tip"><div class="callout-title">Mini Project / Tantangan Bab {num}</div>'
        f'<p>{mini_project}</p></div>\n'
        if mini_project
        else ""
    )
    return f"""<div style="break-inside: avoid;">
<h3 class="exercise-heading" id="{toc_id}" data-toc="{toc_id}">Latihan &amp; Mini Project</h3>
<ol>
{lis}
</ol>
{mp_html}</div>\n"""


def glossary_az(entries: list[tuple[str, str]]) -> str:
    """Group glossary terms alphabetically under bold oversized section letters (A, B, C...)."""
    groups: dict[str, list[tuple[str, str]]] = {}
    for term, desc in sorted(entries, key=lambda x: re.sub(r"[^a-zA-Z]", "", x[0]).upper()):
        m = re.search(r"[A-Za-z]", term)
        letter = m.group(0).upper() if m else "#"
        groups.setdefault(letter, []).append((term, desc))
    out = []
    for letter in sorted(groups.keys()):
        items = "\n".join(
            f'  <div class="glossary-entry"><b>{term}:</b> {desc}</div>'
            for term, desc in groups[letter]
        )
        out.append(f'<div class="glossary-group">\n  <div class="glossary-letter">{letter}</div>\n{items}\n</div>')
    return "\n".join(out) + "\n"
