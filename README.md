# Pyxels

Um gerador de pixel art baseado em vetores 2D, desenvolvido em Python com foco em orientação a objetos, escalabilidade e documentação.

## 🎨 Características

- **Operações Vetoriais**: Sistema completo de vetores 2D para cálculos geométricos precisos
- **Paletas Flexíveis**: Sistema de paletas de cores customizáveis e pré-definidas
- **Múltiplos Formatos**: Suporte a PNG, GIF animado e sprite sheets
- **Padrões Procedurais**: Geradores automáticos de mandalas e padrões geométricos
- **Renderização Otimizada**: Sistema de renderização eficiente com controle de pixel size
- **Processamento em Lote**: Capacidade de gerar múltiplas imagens
- **Testes Abrangentes**: Suite completa de testes unitários
- **CLI Intuitiva**: Interface de linha de comando fácil de usar

## 🚀 Instalação

### Pré-requisitos

- Python 3.9 ou superior
- Poetry (gerenciador de dependências)

### Configuração do Projeto

```bash
# Clone ou crie o diretório do projeto
git clone https://github.com/EuJanderGois/pyxels.git
cd pyxels

# Instale as dependências
poetry install

# Ative o ambiente virtual
poetry env activate
```

### Instalação Manual das Dependências

Se preferir usar pip:

```bash
pip install pillow numpy matplotlib pytest black flake8 mypy
```

## 🎯 Uso Rápido

### Via CLI

```bash
# Gerar mandala básica
poetry run pyxels -o output/mandala.png --pattern mandala

# Gerar padrão geométrico personalizado
poetry run pyxels -w 80 -ht 80 --pixel-size 6 --pattern geometric --palette hue

# Gerar animação
poetry run pyxels --pattern animated -o output/animation.gif
```

### Via Código Python

```python
from pyxels.vector2 import Vector2D
from pyxels.pixel_art import PixelArtCanvas
from pyxels.renderer import PixelArtRenderer
from pyxels.colors import ColorPalette

# Criar canvas
canvas = PixelArtCanvas(64, 64, ColorPalette())

# Desenhar círculo
center = Vector2D(32, 32)
canvas.draw_circle(center, 20, filled=True)

# Salvar como PNG
renderer = PixelArtRenderer(canvas, pixel_size=8)
renderer.save_png("minha_arte.png")
```

## 📁 Estrutura do Projeto

```
pyxels/
├── pyproject.toml
├── README.md
├── .gitignore
├── src/
│   └── pyxels/
│       ├── __init__.py
│       ├── vector2.py
│       ├── pixel_art.py
│       ├── renderer.py
│       ├── colors.py
│       ├── usage.py
│       └── main.py
├── tests/
│   └── test_pyxels.py
```

## 🔧 Configuração de Desenvolvimento

### Formatação e Linting

```bash
# Formatação com Black
poetry run black src/ tests/

# Linting com Flake8
poetry run flake8 src/ tests/

# Type checking com MyPy
poetry run mypy src/
```

### Executar Testes

```bash
# Todos os testes
poetry run pytest

# Com cobertura
poetry run pytest --cov=src/pyxels

# Testes específicos
poetry run pytest tests/test_pyxels.py::TestVector2D::test_addition
```

## 🎨 Exemplos Detalhados

### 1. Formas Básicas

```python
from pyxels.vector2 import Vector2D
from pyxels.pixel_art import PixelArtCanvas
from pyxels.renderer import PixelArtRenderer

canvas = PixelArtCanvas(50, 50)

# Círculo preenchido
canvas.draw_circle(Vector2D(15, 15), 8, color=(255, 0, 0), filled=True)

# Triângulo
vertices = [Vector2D(35, 10), Vector2D(25, 25), Vector2D(45, 25)]
canvas.draw_polygon(vertices, color=(0, 255, 0), filled=True)

# Linha
canvas.draw_line(Vector2D(5, 35), Vector2D(45, 45), color=(0, 0, 255))

renderer = PixelArtRenderer(canvas, pixel_size=10)
renderer.save_png("formas_basicas.png")
```

### 2. Paletas Personalizadas

```python
from pyxels.colors import ColorPalette

# Paleta personalizada
cores_oceano = [
    (13, 43, 69),    # Azul profundo
    (32, 87, 100),   # Azul médio
    (87, 204, 153),  # Verde água
    (128, 237, 153), # Verde claro
    (199, 249, 204)  # Verde muito claro
]

paleta = ColorPalette(cores_oceano)
canvas = PixelArtCanvas(60, 60, paleta, background_color=(13, 43, 69))

# Gerar com paleta personalizada
from pyxels.pixel_art import PixelArtGenerator

PixelArtGenerator.generate_mandala(canvas, layers=5, symmetry=8)

renderer = PixelArtRenderer(canvas, pixel_size=8)
renderer.save_png("paleta_oceano.png")
```

### 3. Animação com Rotação

```python
import math

frames = []
for i in range(16):
    canvas = PixelArtCanvas(40, 40)
    center = Vector2D(20, 20)
    
    # Ângulo de rotação
    angle = (i * 22.5) * math.pi / 180
    
    # Criar forma rotativa
    size = 8
    corners = [
        Vector2D(-size, -size), Vector2D(size, -size),
        Vector2D(size, size), Vector2D(-size, size)
    ]
    
    # Rotacionar e desenhar
    rotated_corners = [corner.rotate(angle) + center for corner in corners]
    canvas.draw_polygon(rotated_corners, filled=True)
    
    frames.append(canvas)

# Salvar como GIF
renderer = PixelArtRenderer(frames[0], pixel_size=12)
renderer.save_gif(frames, "rotacao.gif", duration=100)
```

### 4. Processamento em Lote

```python
from pyxels.renderer import BatchRenderer

# Criar múltiplos canvas
canvases = []
patterns = ["triangles", "circles", "lines"]

for pattern in patterns:
    canvas = PixelArtCanvas(32, 32)
    PixelArtGenerator.generate_geometric_pattern(canvas, pattern, density=0.4)
    canvases.append((canvas, f"pattern_{pattern}.png"))

# Processar em lote
batch_renderer = BatchRenderer("output/lote")
arquivos_salvos = batch_renderer.render_batch(canvases, pixel_size=15)

# Criar sprite sheet
canvas_list = [c for c, _ in canvases]
batch_renderer.create_sprite_sheet(
    canvas_list, "sprite_sheet.png", cols=3, pixel_size=10
)
```

## 🔍 API Referência

### Classes Principais

#### `Vector2D`
```python
Vector2D(x: float, y: float)

# Operações
v1 + v2              # Soma
v1 - v2              # Subtração  
v1 * scalar          # Multiplicação por escalar
v1.magnitude()       # Magnitude do vetor
v1.normalize()       # Normalização
v1.rotate(angle)     # Rotação em radianos
v1.dot_product(v2)   # Produto escalar
```

#### `PixelArtCanvas`
```python
PixelArtCanvas(width: int, height: int, palette: ColorPalette = None)

# Desenho
canvas.set_pixel(position: Vector2D, color: tuple)
canvas.draw_line(start: Vector2D, end: Vector2D, color: tuple)
canvas.draw_circle(center: Vector2D, radius: float, color: tuple, filled: bool)
canvas.draw_polygon(vertices: List[Vector2D], color: tuple, filled: bool)

# Utilidades
canvas.clear(color: tuple)
canvas.apply_noise(intensity: float, noise_function: callable)
```

#### `ColorPalette`
```python
ColorPalette(colors: List[tuple] = None)

# Métodos estáticos
ColorPalette.generate_gradient_palette(start_color, end_color, steps)
ColorPalette.generate_hue_palette(base_hue, saturation, value, count)

# Métodos de instância
palette.add_color(color: tuple)
palette.get_nearest_color(target_color: tuple)
palette.get_random_color()
```

#### `PixelArtRenderer`
```python
PixelArtRenderer(canvas: PixelArtCanvas, pixel_size: int = 1)

renderer.save_png(filename: str)
renderer.save_gif(frames: List[PixelArtCanvas], filename: str, duration: int)
renderer.show_matplotlib(title: str)
renderer.get_stats()
```

## 🎯 Casos de Uso

### 1. Desenvolvimento de Jogos
- Criação de sprites para personagens e objetos
- Geração procedural de texturas e padrões
- Animações de sprites para movimentação

### 2. Arte Digital
- Criação de mandalas e padrões geométricos
- Experimentação com paletas de cores
- Arte generativa baseada em algoritmos

### 3. Educação
- Ensino de conceitos de computação gráfica
- Demonstração de algoritmos de desenho (Bresenham, etc.)
- Visualização de operações vetoriais

### 4. Prototipagem Rápida
- Mockups de interfaces em pixel art
- Placeholders para projetos
- Testes de conceitos visuais

## 🚀 Melhorias Futuras

### Funcionalidades Planejadas
- **Filtros e Efeitos**: Blur, sharpen, emboss
- **Formato SVG**: Exportação vetorial
- **Shaders Customizados**: Sistema de shaders para efeitos avançados
- **Física Simples**: Simulação de partículas
- **Interface Gráfica**: GUI com Kivy
- **Plugins**: Sistema de extensões

### Otimizações
- **Performance**: Uso de NumPy para operações em lote
- **Memória**: Otimização para canvas grandes
- **Paralelização**: Processamento multi-thread
- **Caching**: Cache de operações custosas

### Alternativas Tecnológicas
- **Backend de Renderização**: 
  - OpenGL para aceleração por GPU
  - Skia para renderização de alta qualidade
  - Cairo para gráficos vetoriais
- **Formatos de Saída**:
  - WebP para melhor compressão
  - APNG para animações de alta qualidade
  - MP4 para animações de vídeo

## 🧪 Testes e Qualidade

### Executar Suite de Testes
```bash
# Todos os testes
poetry run pytest -v

# Testes com cobertura
poetry run pytest --cov=src/pyxels --cov-report=html

# Testes de performance
poetry run pytest tests/test_performance.py -v
```

### Métricas de Qualidade
```bash
# Análise estática
poetry run flake8 src/ tests/
poetry run mypy src/
poetry run bandit -r src/

# Complexidade
poetry run radon cc src/ -a
```

## 🤝 Contribuição

### Configuração para Desenvolvimento
```bash
git clone https://github.com/EuJanderGois/pyxels.git
cd pyxels
poetry install --with dev
poetry env activate

# Instalar pre-commit hooks
pre-commit install
```

### Guidelines
1. **Código**: Siga PEP 8 e use type hints
2. **Testes**: Mantenha cobertura > 90%
3. **Documentação**: Docstrings em todas as funções públicas
4. **Commits**: Use conventional commits

### Issues e Pull Requests
- Reporte bugs com exemplos reproduzíveis
- Proposta de features com casos de uso claros
- PRs pequenos e focados em uma funcionalidade

## 📄 Licença

Este projeto está licenciado sob a MIT License - veja o arquivo LICENSE para detalhes.

## 🙏 Agradecimentos

- **Pillow**: Manipulação de imagens
- **NumPy**: Computação numérica eficiente
- **Matplotlib**: Visualização e debugging
- **Poetry**: Gerenciamento de dependências simplificado

## 📞 Suporte

- **Issues**: GitHub Issues para bugs e features
- **Discussões**: GitHub Discussions para dúvidas
- **Email**: jender.man33@gmail.com

---

**Pyxels** - Explorando as possibilidades 🎨

Criado com ❤️.

> Criado com **AUXÍLIO** de IA.