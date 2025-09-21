"""
Módulo para operações com vetores bidimensionais.
"""
from typing import Union, Tuple
import math


class Vector2D:
    """
    Classe para representar e manipular vetores bidimensionais.
    
    Esta classe fornece operações básicas de álgebra vetorial necessárias
    para cálculos geométricos na geração de pixel art.
    """
    
    def __init__(self, x: float = 0.0, y: float = 0.0) -> None:
        """
        Inicializa um vetor 2D.
        
        Args:
            x: Componente x do vetor
            y: Componente y do vetor
        """
        self._x = float(x)
        self._y = float(y)
    
    @property
    def x(self) -> float:
        """Retorna o componente x do vetor."""
        return self._x
    
    @property
    def y(self) -> float:
        """Retorna o componente y do vetor."""
        return self._y
    
    def __add__(self, other: 'Vector2D') -> 'Vector2D':
        """Soma dois vetores."""
        return Vector2D(self.x + other.x, self.y + other.y)
    
    def __sub__(self, other: 'Vector2D') -> 'Vector2D':
        """Subtrai dois vetores."""
        return Vector2D(self.x - other.x, self.y - other.y)
    
    def __mul__(self, scalar: Union[float, int]) -> 'Vector2D':
        """Multiplica o vetor por um escalar."""
        return Vector2D(self.x * scalar, self.y * scalar)
    
    def __rmul__(self, scalar: Union[float, int]) -> 'Vector2D':
        """Multiplicação reversa por escalar."""
        return self.__mul__(scalar)
    
    def __truediv__(self, scalar: Union[float, int]) -> 'Vector2D':
        """Divide o vetor por um escalar."""
        if scalar == 0:
            raise ValueError("Divisão por zero não é permitida")
        return Vector2D(self.x / scalar, self.y / scalar)
    
    def magnitude(self) -> float:
        """Calcula a magnitude (comprimento) do vetor."""
        return math.sqrt(self.x ** 2 + self.y ** 2)
    
    def normalize(self) -> 'Vector2D':
        """
        Retorna um vetor unitário na mesma direção.
        
        Returns:
            Vetor normalizado (magnitude = 1)
            
        Raises:
            ValueError: Se o vetor tem magnitude zero
        """
        mag = self.magnitude()
        if mag == 0:
            raise ValueError("Não é possível normalizar um vetor zero")
        return self / mag
    
    def dot_product(self, other: 'Vector2D') -> float:
        """Calcula o produto escalar com outro vetor."""
        return self.x * other.x + self.y * other.y
    
    def cross_product_z(self, other: 'Vector2D') -> float:
        """
        Calcula a componente z do produto vetorial (para vetores 2D).
        
        Returns:
            Componente z do produto vetorial (self × other)
        """
        return self.x * other.y - self.y * other.x
    
    def rotate(self, angle_rad: float) -> 'Vector2D':
        """
        Rotaciona o vetor por um ângulo em radianos.
        
        Args:
            angle_rad: Ângulo de rotação em radianos
            
        Returns:
            Novo vetor rotacionado
        """
        cos_a = math.cos(angle_rad)
        sin_a = math.sin(angle_rad)
        
        new_x = self.x * cos_a - self.y * sin_a
        new_y = self.x * sin_a + self.y * cos_a
        
        return Vector2D(new_x, new_y)
    
    def to_tuple(self) -> Tuple[float, float]:
        """Converte o vetor para uma tupla (x, y)."""
        return (self.x, self.y)
    
    def to_int_tuple(self) -> Tuple[int, int]:
        """Converte o vetor para uma tupla de inteiros."""
        return (int(round(self.x)), int(round(self.y)))
    
    def __str__(self) -> str:
        """Representação em string do vetor."""
        return f"Vector2D({self.x:.2f}, {self.y:.2f})"
    
    def __repr__(self) -> str:
        """Representação técnica do vetor."""
        return f"Vector2D(x={self.x}, y={self.y})"
    
    def __eq__(self, other: object) -> bool:
        """Compara dois vetores por igualdade."""
        if not isinstance(other, Vector2D):
            return NotImplemented
        return math.isclose(self.x, other.x) and math.isclose(self.y, other.y)