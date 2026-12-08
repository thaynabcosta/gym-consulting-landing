from PIL import Image
from pathlib import Path

IMG = str(Path(__file__).resolve().parent.parent / 'src' / 'images') + '/'
BG = (30, 27, 75)  # #1e1b4b (--color-primary-6)

logo = Image.open(IMG + 'logo_fk_v2.png').convert('RGBA')

# Só o símbolo "FK" (sem o texto "Consultoria de treino"), que não é legível em tamanho pequeno
simbolo = logo.crop((0, 0, logo.width, 310))


def icone_quadrado(tamanho, fundo=None, margem=0.08):
    """Centraliza o logo em um quadrado, sem esticar."""
    tela = Image.new('RGBA', (tamanho, tamanho), fundo or (0, 0, 0, 0))
    lado = int(tamanho * (1 - 2 * margem))
    l = simbolo.copy()
    l.thumbnail((lado, lado), Image.LANCZOS)
    tela.paste(l, ((tamanho - l.width) // 2, (tamanho - l.height) // 2), l)
    return tela


# Favicon: fundo transparente
icone_quadrado(32).save(IMG + 'favicon-32.png', optimize=True)

icone_quadrado(640, fundo=BG + (255,), margem=0.19).convert('RGB').save(
    IMG + 'logo-hero.png', optimize=True)

# Apple touch icon: o iOS preenche transparência com preto, então usa fundo sólido
icone_quadrado(180, fundo=BG + (255,), margem=0.12).convert('RGB').save(
    IMG + 'apple-touch-icon.png', optimize=True)

# Imagem de compartilhamento 1200x630: logo à esquerda, foto à direita
og = Image.new('RGB', (1200, 630), BG)
foto = Image.open(IMG + 'img-ofc.jpeg').convert('RGB').resize((630, 630), Image.LANCZOS)
og.paste(foto, (570, 0))
l = logo.copy()
l.thumbnail((400, 300), Image.LANCZOS)
og.paste(l, ((570 - l.width) // 2, (630 - l.height) // 2), l)
og.save(IMG + 'og-image.jpg', quality=85, optimize=True)