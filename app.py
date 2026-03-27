import http.server
import threading
import urllib.parse
import webbrowser

from renderer import render_markdown

HTML = """<!DOCTYPE html>
<html>
<head>
  <title>Markdown Previewer</title>
  <style>
    body { font-family: -apple-system, Helvetica, Arial, sans-serif; margin: 0; background: #111827; color: #f9fafb; }
    .wrap { display: flex; min-height: 100vh; }
    .pane { width: 50%; padding: 24px; box-sizing: border-box; }
    textarea { width: 100%; height: 80vh; background: #1f2937; color: #f9fafb; border: 1px solid #374151; border-radius: 8px; padding: 16px; font-size: 16px; }
    .preview { background: #ffffff; color: #111827; border-radius: 8px; padding: 24px; min-height: 80vh; }
    h1, h2 { margin-top: 0; }
  </style>
</head>
<body>
  <div class="wrap">
    <div class="pane">
      <h2>Markdown</h2>
      <textarea id="md"># Hello\n\nType **markdown** here.\n\n- item one\n- item two</textarea>
    </div>
    <div class="pane">
      <h2>Preview</h2>
      <div id="preview" class="preview"></div>
    </div>
  </div>
  <script>
    async function updatePreview() {
      const text = document.getElementById("md").value;
      const response = await fetch("/render", {
        method: "POST",
        headers: {"Content-Type": "application/x-www-form-urlencoded"},
        body: "text=" + encodeURIComponent(text)
      });
      document.getElementById("preview").innerHTML = await response.text();
    }
    document.getElementById("md").addEventListener("input", updatePreview);
    updatePreview();
  </script>
</body>
</html>"""

class Handler(http.server.BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path != "/":
            self.send_error(404)
            return
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.end_headers()
        self.wfile.write(HTML.encode())

    def do_POST(self):
        if self.path != "/render":
            self.send_error(404)
            return
        length = int(self.headers.get("Content-Length", 0))
        data = self.rfile.read(length).decode()
        text = urllib.parse.parse_qs(data).get("text", [""])[0]
        rendered = render_markdown(text)
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.end_headers()
        self.wfile.write(rendered.encode())

    def log_message(self, format, *args):
        pass

def main():
    port = 8766
    server = http.server.HTTPServer(("127.0.0.1", port), Handler)
    print(f"Running at http://127.0.0.1:{port}")
    threading.Timer(0.5, lambda: webbrowser.open(f"http://127.0.0.1:{port}")).start()
    server.serve_forever()

if __name__ == "__main__":
    main()
