# Lokale Vorschau wie auf GitHub Pages (Adressen ohne .html): python3 serve.py
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

HERE = Path(__file__).parent

class Handler(SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(HERE), **kwargs)

    def translate_path(self, path):
        local = super().translate_path(path)
        p = Path(local)
        if not p.exists() and p.with_suffix('.html').is_file():
            return str(p.with_suffix('.html'))
        return local

print('http://localhost:8000')
ThreadingHTTPServer(('', 8000), Handler).serve_forever()
