# 🚀 GUIA DE CONFIGURAÇÃO E EXECUÇÃO

## 1. Configuração Inicial

### Pré-requisitos
- Python 3.9+
- Poetry instalado (https://python-poetry.org/docs/#installation)

### Passo a Passo
```bash
# 1. Criar estrutura do projeto
mkdir pixel-art-generator
cd pixel-art-generator

# 2. Criar todos os arquivos (copie o conteúdo dos arquivos acima)
# - pyproject.toml
# - README.md  
# - .gitignore
# - src/pixel_art_generator/__init__.py (arquivo vazio)
# - src/pixel_art_generator/core/__init__.py (arquivo vazio)
# - src/pixel_art_generator/utils/__init__.py (arquivo vazio)
# - tests/__init__.py (arquivo vazio)
# - E todos os arquivos .py mostrados acima

# 3. Instalar dependências
poetry install

# 4. Ativar ambiente virtual
poetry shell
```

## 2. Execução Básica

### Via CLI
```bash
# Mandala básica
poetry run python -m src.pixel_art_generator.main --output output/mandala.png

# Padrão geométrico
poetry run python -m src.pixel_art_generator.main --pattern geometric --width 80 --height 80

# Animação
poetry run python -m src.pixel_art_generator.main --pattern animated --output output/animation.gif
```

### Via Exemplos
```bash
# Executar todos os exemplos
poetry run python examples/basic_usage.py
```

### Via Testes
```bash
# Executar testes
poetry run pytest -v

# Com cobertura
poetry run pytest --cov=src/pixel_art_generator
```

## 3. Desenvolvimento

### Formatação
```bash
poetry run black src/ tests/ examples/
poetry run flake8 src/ tests/
```

### Análise de Tipos
```bash
poetry run mypy src/
```

## 4. Casos de Uso Comuns

### Script Personalizado
```python
# meu_script.py
import sys
sys.path.append('src')

from pixel_art_generator.core.vector2d import Vector2D
from pixel_art_generator.core.pixel_art import PixelArtCanvas
from pixel_art_generator.core.renderer import PixelArtRenderer

canvas = PixelArtCanvas(32, 32)
canvas.draw_circle(Vector2D(16, 16), 10, filled=True)

renderer = PixelArtRenderer(canvas, pixel_size=16)
renderer.save_png("minha_arte.png")
print("Arte criada!")
```

Executar: `poetry run python meu_script.py`
# Estrutura do Projeto
```
pixel-art-generator/
├── pyproject.toml
├── README.md
├── .gitignore
├── src/
│   └── pixel_art_generator/
│       ├── __init__.py
│       ├── core/
│       │   ├── __init__.py
│       │   ├── vector2d.py
│       │   ├── pixel_art.py
│       │   └── renderer.py
│       ├── utils/
│       │   ├── __init__.py
│       │   └── colors.py
│       └── main.py
├── tests/
│   ├── __init__.py
│   └── test_pixel_art.py
└── examples/
    └── basic_usage.py
```