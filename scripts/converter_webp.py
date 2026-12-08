from pathlib import Path
from PIL import Image

IMG = Path(__file__).resolve().parent.parent / 'src' / 'images'

# arquivo de origem -> qualidade do WebP (0 a 100)
ARQUIVOS = {
    'background-mobile.png': 80,
    'img-ofc.jpeg': 80,
    'logo_fk_v2.png': 85,
    'foto-hero.jpg': 85,
}

for nome, qualidade in ARQUIVOS.items():
    origem = IMG / nome
    destino = origem.with_suffix('.webp')
    Image.open(origem).save(destino, 'WEBP', quality=qualidade, method=6)
    print(f'{nome}: {origem.stat().st_size // 1024} KB -> {destino.name}: {destino.stat().st_size // 1024} KB')