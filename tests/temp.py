# ==================== tests/test_pixel_art.py ====================
"""
Testes unitários para o gerador de pixel art.
"""
import pytest
import math

from pixels_claude.vector2 import Vector2D
from pixels_claude.pixel_art import PixelArtCanvas
from pixels_claude.colors import ColorPalette


class TestVector2D:
    """Testes para a classe Vector2D."""
    
    def test_initialization(self):
        """Testa inicialização do vetor."""
        v = Vector2D(3, 4)
        assert v.x == 3
        assert v.y == 4
    
    def test_addition(self):
        """Testa soma de vetores."""
        v1 = Vector2D(1, 2)
        v2 = Vector2D(3, 4)
        result = v1 + v2
        assert result.x == 4
        assert result.y == 6
    
    def test_subtraction(self):
        """Testa subtração de vetores."""
        v1 = Vector2D(5, 7)
        v2 = Vector2D(2, 3)
        result = v1 - v2
        assert result.x == 3
        assert result.y == 4
    
    def test_scalar_multiplication(self):
        """Testa multiplicação por escalar."""
        v = Vector2D(2, 3)
        result = v * 2.5
        assert result.x == 5.0
        assert result.y == 7.5
    
    def test_magnitude(self):
        """Testa cálculo de magnitude."""
        v = Vector2D(3, 4)
        assert v.magnitude() == 5.0
    
    def test_normalization(self):
        """Testa normalização do vetor."""
        v = Vector2D(3, 4)
        normalized = v.normalize()
        assert abs(normalized.magnitude() - 1.0) < 1e-10
    
    def test_dot_product(self):
        """Testa produto escalar."""
        v1 = Vector2D(2, 3)
        v2 = Vector2D(4, 5)
        assert v1.dot_product(v2) == 23
    
    def test_rotation(self):
        """Testa rotação do vetor."""
        v = Vector2D(1, 0)
        rotated = v.rotate(math.pi / 2)  # 90 graus
        assert abs(rotated.x) < 1e-10
        assert abs(rotated.y - 1.0) < 1e-10
    
    def test_zero_vector_normalization(self):
        """Testa que vetor zero não pode ser normalizado."""
        v = Vector2D(0, 0)
        with pytest.raises(ValueError):
            v.normalize()


class TestColorPalette:
    """Testes para a classe ColorPalette."""
    
    def test_initialization_default(self):
        """Testa inicialização com paleta padrão."""
        palette = ColorPalette()
        assert len(palette) > 0
    
    def test_initialization_custom(self):
        """Testa inicialização com paleta customizada."""
        colors = [(255, 0, 0), (0, 255, 0), (0, 0, 255)]
        palette = ColorPalette(colors)
        assert len(palette) == 3
        assert palette[0] == (255, 0, 0)
    
    def test_add_color(self):
        """Testa adição de cor."""
        palette = ColorPalette([])
        palette.add_color((255, 255, 255))
        assert len(palette) == 1
        assert (255, 255, 255) in palette.colors
    
    def test_nearest_color(self):
        """Testa busca por cor mais próxima."""
        colors = [(255, 0, 0), (0, 255, 0), (0, 0, 255)]
        palette = ColorPalette(colors)
        
        # Cor mais próxima do vermelho
        nearest = palette.get_nearest_color((200, 50, 50))
        assert nearest == (255, 0, 0)
    
    def test_gradient_generation(self):
        """Testa geração de paleta gradiente."""
        palette = ColorPalette.generate_gradient_palette(
            (255, 0, 0), (0, 0, 255), steps=3
        )
        assert len(palette) == 3
        assert palette[0] == (255, 0, 0)
        assert palette[2] == (0, 0, 255)


class TestPixelArtCanvas:
    """Testes para a classe PixelArtCanvas."""
    
    def test_initialization(self):
        """Testa inicialização do canvas."""
        canvas = PixelArtCanvas(10, 8)
        assert canvas.width == 10
        assert canvas.height == 8
    
    def test_invalid_dimensions(self):
        """Testa dimensões inválidas."""
        with pytest.raises(ValueError):
            PixelArtCanvas(0, 10)
        with pytest.raises(ValueError):
            PixelArtCanvas(10, -5)
    
    def test_set_get_pixel(self):
        """Testa definir e obter pixel."""
        canvas = PixelArtCanvas(5, 5)
        color = (255, 0, 0)
        position = Vector2D(2, 3)
        
        canvas.set_pixel(position, color)
        assert canvas.get_pixel(position) == color
    
    def test_pixel_bounds(self):
        """Testa limites do canvas."""
        canvas = PixelArtCanvas(3, 3)
        color = (255, 0, 0)
        
        # Pixel dentro dos limites
        canvas.set_pixel(Vector2D(1, 1), color)
        assert canvas.get_pixel(Vector2D(1, 1)) == color
        
        # Pixel fora dos limites (não deve gerar erro)
        canvas.set_pixel(Vector2D(5, 5), color)
        # Deve retornar cor de fundo
        bg_color = canvas.get_pixel(Vector2D(5, 5))
        assert bg_color is not None
    
    def test_clear_canvas(self):
        """Testa limpeza do canvas."""
        canvas = PixelArtCanvas(3, 3)
        
        # Define alguns pixels
        canvas.set_pixel(Vector2D(0, 0), (255, 0, 0))
        canvas.set_pixel(Vector2D(1, 1), (0, 255, 0))
        
        # Limpa o canvas
        clear_color = (0, 0, 255)
        canvas.clear(clear_color)
        
        # Verifica se todos os pixels foram limpos
        assert canvas.get_pixel(Vector2D(0, 0)) == clear_color
        assert canvas.get_pixel(Vector2D(1, 1)) == clear_color


class TestIntegration:
    """Testes de integração."""
    
    def test_complete_workflow(self):
        """Testa fluxo completo de criação."""
        # Cria canvas
        palette = ColorPalette([(255, 0, 0), (0, 255, 0)])
        canvas = PixelArtCanvas(20, 20, palette)
        
        # Desenha linha
        start = Vector2D(0, 0)
        end = Vector2D(10, 10)
        canvas.draw_line(start, end, (255, 0, 0))
        
        # Verifica que a linha foi desenhada
        # (pelo menos alguns pixels devem ter mudado)
        data = canvas.get_canvas_data()
        red_pixels = sum(
            1 for row in data for pixel in row 
            if pixel == (255, 0, 0)
        )
        assert red_pixels > 0
    
    def test_circle_drawing(self):
        """Testa desenho de círculo."""
        canvas = PixelArtCanvas(21, 21)
        center = Vector2D(10, 10)
        
        # Círculo preenchido
        canvas.draw_circle(center, 5, (255, 0, 0), filled=True)
        
        # Verifica que o centro está preenchido
        assert canvas.get_pixel(center) == (255, 0, 0)
        
        # Círculo vazio
        canvas.draw_circle(center, 8, (0, 255, 0), filled=False)
        
        # Verifica que pixels da borda têm a cor certa
        data = canvas.get_canvas_data()
        green_pixels = sum(
            1 for row in data for pixel in row 
            if pixel == (0, 255, 0)
        )
        assert green_pixels > 0





# ==================== pyproject.toml ====================
PYPROJECT_TOML = '''[tool.poetry]
name = "pixel-art-generator"
version = "0.1.0"
description = "Gerador de pixel art baseado em vetores 2D"
authors = ["Seu Nome <seu.email@exemplo.com>"]
readme = "README.md"
packages = [{include = "pixel_art_generator", from = "src"}]

[tool.poetry.dependencies]
python = "^3.9"
pillow = "^10.0.0"
numpy = "^1.24.0"
matplotlib = "^3.7.0"

[tool.poetry.group.dev.dependencies]
pytest = "^7.4.0"
black = "^23.0.0"
flake8 = "^6.0.0"
mypy = "^1.5.0"

[build-system]
requires = ["poetry-core"]
build-backend = "poetry.core.masonry.api"

[tool.poetry.scripts]
pixel-art = "pixel_art_generator.main:main"
'''
