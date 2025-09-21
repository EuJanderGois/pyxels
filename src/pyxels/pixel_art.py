"""
Módulo principal para geração de pixel art baseado em vetores 2D.
"""
from typing import List, Tuple, Optional, Callable, Union
import math
import random
from pyxels.vector2 import Vector2D
from pyxels.colors import Color, ColorPalette


class PixelArtCanvas:
    """
    Canvas para criação de pixel art usando operações vetoriais.
    
    Esta classe fornece uma interface para desenhar formas geométricas
    baseadas em vetores e convertê-las em pixel art.
    """
    
    def __init__(self, width: int, height: int, 
                 palette: Optional[ColorPalette] = None,
                 background_color: Optional[Color] = None):
        """
        Inicializa o canvas de pixel art.
        
        Args:
            width: Largura do canvas em pixels
            height: Altura do canvas em pixels
            palette: Paleta de cores a ser usada
            background_color: Cor de fundo (se None, usa a primeira cor da paleta)
        """
        if width <= 0 or height <= 0:
            raise ValueError("Largura e altura devem ser positivas")
        
        self._width = width
        self._height = height
        self._palette = palette or ColorPalette()
        
        # Inicializa o canvas com a cor de fundo
        self._background_color = (
            background_color or 
            self._palette.colors[0] if self._palette.colors else (0, 0, 0)
        )
        
        # Canvas como matriz de cores
        self._canvas: List[List[Color]] = [
            [self._background_color for _ in range(width)] 
            for _ in range(height)
        ]
    
    @property
    def width(self) -> int:
        """Retorna a largura do canvas."""
        return self._width
    
    @property
    def height(self) -> int:
        """Retorna a altura do canvas."""
        return self._height
    
    @property
    def palette(self) -> ColorPalette:
        """Retorna a paleta de cores."""
        return self._palette
    
    def clear(self, color: Optional[Color] = None) -> None:
        """
        Limpa o canvas com uma cor específica.
        
        Args:
            color: Cor para limpar o canvas (se None, usa cor de fundo)
        """
        clear_color = color or self._background_color
        for y in range(self._height):
            for x in range(self._width):
                self._canvas[y][x] = clear_color
    
    def set_pixel(self, position: Vector2D, color: Color) -> None:
        """
        Define a cor de um pixel específico.
        
        Args:
            position: Posição do pixel como Vector2D
            color: Cor RGB do pixel
        """
        x, y = position.to_int_tuple()
        if 0 <= x < self._width and 0 <= y < self._height:
            self._canvas[y][x] = color
    
    def get_pixel(self, position: Vector2D) -> Color:
        """
        Obtém a cor de um pixel específico.
        
        Args:
            position: Posição do pixel como Vector2D
            
        Returns:
            Cor RGB do pixel
        """
        x, y = position.to_int_tuple()
        if 0 <= x < self._width and 0 <= y < self._height:
            return self._canvas[y][x]
        return self._background_color
    
    def draw_line(self, start: Vector2D, end: Vector2D, 
                  color: Optional[Color] = None) -> None:
        """
        Desenha uma linha entre dois pontos usando algoritmo de Bresenham.
        
        Args:
            start: Ponto inicial da linha
            end: Ponto final da linha
            color: Cor da linha (se None, usa cor aleatória da paleta)
        """
        draw_color = color or self._palette.get_random_color()
        
        x0, y0 = start.to_int_tuple()
        x1, y1 = end.to_int_tuple()
        
        # Algoritmo de Bresenham
        dx = abs(x1 - x0)
        dy = abs(y1 - y0)
        sx = 1 if x0 < x1 else -1
        sy = 1 if y0 < y1 else -1
        err = dx - dy
        
        x, y = x0, y0
        
        while True:
            self.set_pixel(Vector2D(x, y), draw_color)
            
            if x == x1 and y == y1:
                break
                
            e2 = 2 * err
            if e2 > -dy:
                err -= dy
                x += sx
            if e2 < dx:
                err += dx
                y += sy
    
    def draw_circle(self, center: Vector2D, radius: float, 
                   color: Optional[Color] = None, filled: bool = False) -> None:
        """
        Desenha um círculo.
        
        Args:
            center: Centro do círculo
            radius: Raio do círculo
            color: Cor do círculo
            filled: Se True, preenche o círculo
        """
        draw_color = color or self._palette.get_random_color()
        cx, cy = center.to_int_tuple()
        r = int(radius)
        
        if filled:
            # Círculo preenchido
            for y in range(cy - r, cy + r + 1):
                for x in range(cx - r, cx + r + 1):
                    if (x - cx) ** 2 + (y - cy) ** 2 <= r ** 2:
                        self.set_pixel(Vector2D(x, y), draw_color)
        else:
            # Círculo vazado usando algoritmo de Bresenham para círculo
            x = 0
            y = r
            d = 3 - 2 * r
            
            while x <= y:
                # Desenha os 8 pontos simétricos
                points = [
                    (cx + x, cy + y), (cx - x, cy + y),
                    (cx + x, cy - y), (cx - x, cy - y),
                    (cx + y, cy + x), (cx - y, cy + x),
                    (cx + y, cy - x), (cx - y, cy - x)
                ]
                
                for px, py in points:
                    self.set_pixel(Vector2D(px, py), draw_color)
                
                if d < 0:
                    d = d + 4 * x + 6
                else:
                    d = d + 4 * (x - y) + 10
                    y -= 1
                x += 1
    
    def draw_polygon(self, vertices: List[Vector2D], 
                    color: Optional[Color] = None, filled: bool = False) -> None:
        """
        Desenha um polígono definido por vértices.
        
        Args:
            vertices: Lista de vértices do polígono
            color: Cor do polígono
            filled: Se True, preenche o polígono
        """
        if len(vertices) < 3:
            raise ValueError("Polígono deve ter pelo menos 3 vértices")
        
        draw_color = color or self._palette.get_random_color()
        
        # Desenha as bordas
        for i in range(len(vertices)):
            next_i = (i + 1) % len(vertices)
            self.draw_line(vertices[i], vertices[next_i], draw_color)
        
        if filled:
            # Preenchimento usando scan line (simplificado)
            min_y = min(int(v.y) for v in vertices)
            max_y = max(int(v.y) for v in vertices)
            
            for y in range(min_y, max_y + 1):
                intersections = []
                
                for i in range(len(vertices)):
                    v1 = vertices[i]
                    v2 = vertices[(i + 1) % len(vertices)]
                    
                    if v1.y != v2.y:  # Evita divisão por zero
                        if min(v1.y, v2.y) <= y < max(v1.y, v2.y):
                            x = v1.x + (y - v1.y) * (v2.x - v1.x) / (v2.y - v1.y)
                            intersections.append(int(x))
                
                intersections.sort()
                
                # Preenche entre pares de interseções
                for i in range(0, len(intersections), 2):
                    if i + 1 < len(intersections):
                        for x in range(intersections[i], intersections[i + 1] + 1):
                            self.set_pixel(Vector2D(x, y), draw_color)
    
    def apply_noise(self, intensity: float = 0.1, 
                   noise_function: Optional[Callable[[Vector2D], float]] = None) -> None:
        """
        Aplica ruído ao canvas para efeito de textura.
        
        Args:
            intensity: Intensidade do ruído (0-1)
            noise_function: Função de ruído personalizada
        """
        if noise_function is None:
            # Ruído aleatório simples
            def default_noise(pos: Vector2D) -> float:
                return random.random()
            noise_function = default_noise
        
        for y in range(self._height):
            for x in range(self._width):
                pos = Vector2D(x, y)
                noise_value = noise_function(pos)
                
                if noise_value < intensity:
                    # Aplica uma cor aleatória da paleta
                    new_color = self._palette.get_random_color()
                    self.set_pixel(pos, new_color)
    
    def get_canvas_data(self) -> List[List[Color]]:
        """
        Retorna os dados do canvas como matriz de cores.
        
        Returns:
            Matriz bidimensional de cores RGB
        """
        return [row.copy() for row in self._canvas]


class PixelArtGenerator:
    """
    Gerador de pixel art com padrões e formas predefinidas.
    """
    
    @staticmethod
    def generate_geometric_pattern(canvas: PixelArtCanvas, 
                                 pattern_type: str = "triangles",
                                 density: float = 0.3) -> None:
        """
        Gera um padrão geométrico no canvas.
        
        Args:
            canvas: Canvas para desenhar
            pattern_type: Tipo do padrão ("triangles", "circles", "lines")
            density: Densidade do padrão (0-1)
        """
        num_shapes = int(canvas.width * canvas.height * density / 100)
        
        for _ in range(num_shapes):
            # Posição aleatória
            center = Vector2D(
                random.randint(0, canvas.width - 1),
                random.randint(0, canvas.height - 1)
            )
            
            if pattern_type == "triangles":
                # Triângulo aleatório
                size = random.randint(5, 20)
                vertices = [
                    center + Vector2D(0, -size),
                    center + Vector2D(-size, size),
                    center + Vector2D(size, size)
                ]
                canvas.draw_polygon(vertices, filled=random.choice([True, False]))
            
            elif pattern_type == "circles":
                # Círculo aleatório
                radius = random.randint(3, 15)
                canvas.draw_circle(center, radius, filled=random.choice([True, False]))
            
            elif pattern_type == "lines":
                # Linha aleatória
                length = random.randint(10, 30)
                angle = random.uniform(0, 2 * math.pi)
                end = center + Vector2D(math.cos(angle), math.sin(angle)) * length
                canvas.draw_line(center, end)
    
    @staticmethod
    def generate_mandala(canvas: PixelArtCanvas, 
                        center: Optional[Vector2D] = None,
                        layers: int = 5,
                        symmetry: int = 8) -> None:
        """
        Gera um padrão de mandala.
        
        Args:
            canvas: Canvas para desenhar
            center: Centro da mandala (se None, usa o centro do canvas)
            layers: Número de camadas
            symmetry: Número de eixos de simetria
        """
        if center is None:
            center = Vector2D(canvas.width // 2, canvas.height // 2)
        
        max_radius = min(canvas.width, canvas.height) // 2 - 5
        
        for layer in range(1, layers + 1):
            radius = (max_radius * layer) // layers
            
            for i in range(symmetry):
                angle = (2 * math.pi * i) / symmetry
                
                # Ponto na circunferência
                point = center + Vector2D(
                    math.cos(angle) * radius,
                    math.sin(angle) * radius
                )
                
                # Desenha círculo pequeno
                canvas.draw_circle(point, 2 + layer, filled=True)
                
                # Conecta ao centro com linha
                if layer > 1:
                    canvas.draw_line(center, point)
        
        # Círculo central
        canvas.draw_circle(center, 3, filled=True)