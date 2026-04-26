#!/usr/bin/env python3
"""
HTML + CSS → Imagem para Instagram
Uso: python convert.py
"""

from playwright.sync_api import sync_playwright

# ── Coloque seu HTML + CSS aqui ──────────────────────────────────────────────

HTML = """
<!DOCTYPE html>
<html>
<head>
<meta charset="UTF-8">
<style>
  * { margin: 0; padding: 0; box-sizing: border-box; }

  body {
    width: 1080px;
    height: 1080px;
    display: flex;
    align-items: center;
    justify-content: center;
    background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    font-family: 'Segoe UI', sans-serif;
  }

  .card {
    background: white;
    border-radius: 24px;
    padding: 60px;
    max-width: 800px;
    text-align: center;
    box-shadow: 0 20px 60px rgba(0,0,0,0.3);
  }

  h1 {
    font-size: 56px;
    color: #1a1a2e;
    margin-bottom: 20px;
  }

  p {
    font-size: 28px;
    color: #555;
    line-height: 1.6;
  }

  .tag {
    display: inline-block;
    margin-top: 30px;
    padding: 10px 24px;
    background: #667eea;
    color: white;
    border-radius: 50px;
    font-size: 22px;
  }
</style>
</head>
<body>
  <div class="card">
    <h1>Olá, Instagram! 👋</h1>
    <p>Esse post foi gerado automaticamente a partir de HTML e CSS.</p>
    <span class="tag">#python #automation</span>
  </div>
</body>
</html>
"""

# ── Configurações ─────────────────────────────────────────────────────────────

OUTPUT_FILE = "output.png"

# Formatos comuns do Instagram:
#   Quadrado:  1080 x 1080
#   Retrato:   1080 x 1350
#   Paisagem:  1080 x 566
WIDTH  = 1080
HEIGHT = 1080

# ── Conversão ─────────────────────────────────────────────────────────────────

def convert():
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page(viewport={"width": WIDTH, "height": HEIGHT})
        page.set_content(HTML, wait_until="networkidle")
        page.screenshot(path=OUTPUT_FILE, clip={"x": 0, "y": 0, "width": WIDTH, "height": HEIGHT})
        browser.close()
    print(f"Imagem salva em: {OUTPUT_FILE}")

if __name__ == "__main__":
    convert()
