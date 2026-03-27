from html import escape


def _format_inline(text: str) -> str:
    escaped = escape(text)
    parts = []
    i = 0
    bold_marker_index = None
    italic_marker_index = None

    while i < len(escaped):
        if escaped.startswith("**", i):
            if bold_marker_index is None:
                bold_marker_index = len(parts)
                parts.append("<strong>")
            else:
                parts.append("</strong>")
                bold_marker_index = None
            i += 2
            continue
        if escaped[i] == "*":
            if italic_marker_index is None:
                italic_marker_index = len(parts)
                parts.append("<em>")
            else:
                parts.append("</em>")
                italic_marker_index = None
            i += 1
            continue
        parts.append(escaped[i])
        i += 1

    if bold_marker_index is not None:
        parts[bold_marker_index] = "**"
    if italic_marker_index is not None:
        parts[italic_marker_index] = "*"
    return "".join(parts)


def render_markdown(text: str) -> str:
    lines = text.splitlines()
    html_parts = []
    list_items = []
    paragraph_lines = []

    def flush_list() -> None:
        nonlocal list_items
        if list_items:
            items = "\n".join(f"<li>{_format_inline(item)}</li>" for item in list_items)
            html_parts.append(f"<ul>\n{items}\n</ul>")
            list_items = []

    def flush_paragraph() -> None:
        nonlocal paragraph_lines
        if paragraph_lines:
            html_parts.append(f"<p>{_format_inline(' '.join(paragraph_lines))}</p>")
            paragraph_lines = []

    for raw_line in lines:
        stripped = raw_line.strip()

        if not stripped:
            flush_paragraph()
            flush_list()
            continue

        if stripped.startswith("## "):
            flush_paragraph()
            flush_list()
            html_parts.append(f"<h2>{_format_inline(stripped[3:])}</h2>")
            continue

        if stripped.startswith("# "):
            flush_paragraph()
            flush_list()
            html_parts.append(f"<h1>{_format_inline(stripped[2:])}</h1>")
            continue

        if stripped.startswith("- "):
            flush_paragraph()
            list_items.append(stripped[2:])
            continue

        flush_list()
        paragraph_lines.append(stripped)

    flush_paragraph()
    flush_list()
    return "\n".join(html_parts)
