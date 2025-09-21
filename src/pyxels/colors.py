"""
Módulo para gerenciamento de cores e paletas.
"""
from typing import Tuple, List, Dict, Union
import colorsys
import random


Color = Tuple[int, int, int]  # Type alias para RGB


class ColorPalette:
    """
    Classe para gerenciar paletas de cores para pixel art.
    """
    
    # Paletas pré-definidas
    RETRO_PALETTE: List[Color] = [
        (34, 32, 52),     # Azul escuro
        (69, 40, 60),     # Roxo escuro
        (102, 57, 49),    # Marrom
        (143, 86, 59),    # Marrom claro
        (223, 113, 38),   # Laranja
        (217, 160, 102),  # Bege
        (238, 195, 154),  # Creme
        (251, 242, 54),   # Amarelo
        (153, 229, 80),   # Verde claro
        (106, 190, 48),   # Verde
        (55, 148, 110),   # Verde azulado
        (75, 105, 47),    # Verde escuro
        (82, 75, 36),     # Verde oliva
        (50, 60, 57),     # Cinza escuro
        (63, 63, 116),    # Azul
        (48, 96, 130),    # Azul médio
    ]
    
    MONOCHROME_PALETTE: List[Color] = [
        (0, 0, 0),        # Preto
        (64, 64, 64),     # Cinza escuro
        (128, 128, 128),  # Cinza médio
        (192, 192, 192),  # Cinza claro
        (255, 255, 255),  # Branco
    ]
    
    def __init__(self, colors: List[Color] = None):
        """
        Inicializa a paleta de cores.
        
        Args:
            colors: Lista de cores RGB. Se None, usa a paleta retro.
        """
        self._colors = colors if colors is not None else self.RETRO_PALETTE.copy()
    
    @property
    def colors(self) -> List[Color]:
        """Retorna a lista de cores da paleta."""
        return self._colors.copy()
    
    def add_color(self, color: Color) -> None:
        """Adiciona uma cor à paleta."""
        if color not in self._colors:
            self._colors.append(color)
    
    def remove_color(self, color: Color) -> None:
        """Remove uma cor da paleta."""
        if color in self._colors:
            self._colors.remove(color)
    
    def get_random_color(self) -> Color:
        """Retorna uma cor aleatória da paleta."""
        return random.choice(self._colors)
    
    def get_nearest_color(self, target_color: Color) -> Color:
        """
        Encontra a cor mais próxima na paleta para uma cor alvo.
        
        Args:
            target_color: Cor RGB alvo
            
        Returns:
            Cor mais próxima da paleta
        """
        if not self._colors:
            raise ValueError("Paleta vazia")
        
        min_distance = float('inf')
        nearest_color = self._colors[0]
        
        for color in self._colors:
            distance = self._color_distance(target_color, color)
            if distance < min_distance:
                min_distance = distance
                nearest_color = color
        
        return nearest_color
    
    @staticmethod
    def _color_distance(color1: Color, color2: Color) -> float:
        """Calcula a distância euclidiana entre duas cores."""
        return sum((a - b) ** 2 for a, b in zip(color1, color2)) ** 0.5
    
    @classmethod
    def generate_gradient_palette(cls, start_color: Color, end_color: Color, 
                                steps: int = 8) -> 'ColorPalette':
        """
        Gera uma paleta com gradiente entre duas cores.
        
        Args:
            start_color: Cor inicial
            end_color: Cor final
            steps: Número de cores no gradiente
            
        Returns:
            Nova paleta com gradiente
        """
        colors = []
        for i in range(steps):
            t = i / (steps - 1) if steps > 1 else 0
            color = (
                int(start_color[0] + (end_color[0] - start_color[0]) * t),
                int(start_color[1] + (end_color[1] - start_color[1]) * t),
                int(start_color[2] + (end_color[2] - start_color[2]) * t)
            )
            colors.append(color)
        
        return cls(colors)
    
    @classmethod
    def generate_hue_palette(cls, base_hue: float = 0.0, 
                           saturation: float = 0.8, 
                           value: float = 0.9, 
                           count: int = 8) -> 'ColorPalette':
        """
        Gera uma paleta baseada em variações de matiz.
        
        Args:
            base_hue: Matiz base (0-1)
            saturation: Saturação (0-1)
            value: Valor/brilho (0-1)
            count: Número de cores
            
        Returns:
            Nova paleta com variações de matiz
        """
        colors = []
        for i in range(count):
            hue = (base_hue + i / count) % 1.0
            rgb_float = colorsys.hsv_to_rgb(hue, saturation, value)
            rgb_int = tuple(int(c * 255) for c in rgb_float)
            colors.append(rgb_int)
        
        return cls(colors)
    
    def __len__(self) -> int:
        """Retorna o número de cores na paleta."""
        return len(self._colors)
    
    def __getitem__(self, index: int) -> Color:
        """Acesso por índice às cores da paleta."""
        return self._colors[index]
    
    def __iter__(self):
        """Permite iteração sobre as cores da paleta."""
        return iter(self._colors)