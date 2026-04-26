# HTML to Image

Converte HTML + CSS em imagem PNG pronta para postar no Instagram.

---

## Requisitos

- Python 3.8+
- pip3

---

## Instalação

**1. Instale o Playwright:**

```bash
pip3 install playwright
```

**2. Instale o navegador Chromium:**

```bash
python3 -m playwright install chromium
```

---

## Como usar

**1. Abra o arquivo `convert.py` e edite a variável `HTML`** com o seu conteúdo:

```python
HTML = """
<!DOCTYPE html>
<html>
<head>
<style>
  body {
    width: 1080px;
    height: 1080px;
    /* seu CSS aqui */
  }
</style>
</head>
<body>
  <!-- seu HTML aqui -->
</body>
</html>
"""
```

**2. Escolha o formato** alterando `WIDTH` e `HEIGHT`:

| Formato      | Largura | Altura | Uso                        |
|--------------|---------|--------|----------------------------|
| Quadrado     | 1080    | 1080   | Feed padrão                |
| Retrato      | 1080    | 1350   | Feed vertical / mais reach |
| Paisagem     | 1080    | 566    | Feed horizontal            |
| Stories      | 1080    | 1920   | Stories e Reels            |

**3. Rode o script:**

```bash
python3 convert.py
```

A imagem será salva como `output.png` na mesma pasta.

---

## Dicas de CSS

**Google Fonts** — funciona normalmente, basta adicionar o `<link>` no `<head>`:

```html
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;700&display=swap" rel="stylesheet">
```

**Centralizar conteúdo** — padrão recomendado para o `body`:

```css
body {
  width: 1080px;
  height: 1080px;
  display: flex;
  align-items: center;
  justify-content: center;
}
```

**Imagens locais** — use o caminho absoluto:

```html
<img src="/Users/voce/imagens/foto.jpg">
```

---

## Exemplo de resultado

O template padrão gera uma imagem assim:

![Exemplo](output.png)

---

## Estrutura do projeto

```
html-to-image/
├── convert.py   # script principal
├── output.png   # imagem gerada
└── README.md    # este tutorial
```
