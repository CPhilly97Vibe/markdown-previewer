from html import escape

def render_markdown(text: str) -> str:
    lines = text.splitlines()
    html_parts = []
    in_list = False

    for raw_line in lines:
        line = raw_line.strip()
        if not line:
            if in_list:
                html_parts.append("</ul>")
                in_list = False
            continue

        if line.startswith("# "):
            if in_list:
                html_parts.append("</ul>")
                in_list = False
            html_parts.append(f"<h1>{escape(line[2:])}</h1>")
        elif line.startswith("## "):
            if in_list:
                html_parts.append("</ul>")
                in_list = False
            html_parts.append(f"<h2>{escape(line[3:])}</h2>")
        elif line.startswith("- "):
            if not in_list:
                html_parts.append("<ul>")
                in_list = True
            html_parts.append(f"<li>{escape(line[2:])}</li>")
        else:
            if in_list:
                html_parts.append("</ul>")
                in_list = False
            html_parts.append(f"<p>{escape(line)}</p>")

    if in_list:
        html_parts.append("</ul>")

    html = "\n".join(html_parts)
    html = html.replace("**", "__BOLD__", 1).replace("**", "__/BOLD__", 1) if html.count("**") >= 2 else html
    html = html.replace("*", "__ITALIC__", 1).replace("*", "__/ITALIC__", 1) if html.count("*") >= 2 else html
    html = html.replace("__BOLD__", "<strong>").replace("__/BOLD__", "</strong>")
    html = html.replace("__ITALIC__", "<em>").replace("__/ITALIC__", "</em>")
    return html
