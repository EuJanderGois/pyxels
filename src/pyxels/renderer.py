"""
Módulo para renderização e salvamento de pixel art.
"""
from typing import List, Optional, Tuple
import os
from PIL import Image, ImageDraw
import matplotlib.pyplot as plt
import numpy as np

from pyxels.pixel_art import PixelArtCanvas
from pyxels.colors import Color


class PixelArtRenderer:
    """
    Classe responsável por renderizar e salvar pixel art.
    """
    
    def __init__(self, canvas: PixelArtCanvas, pixel_size: int = 1):
        """
        Inicializa o renderizador.
        
        Args:
            canvas: Canvas com a pixel art
            pixel_size: Tamanho de cada pixel na imagem final
        """
        self._canvas = canvas
        self._pixel_size = max(1, pixel_size)
    
    def to_pil_image(self) -> Image.Image:
        """
        Converte o canvas para uma imagem PIL.
        
        Returns:
            Imagem PIL da pixel art
        """
        canvas_data = self._canvas.get_canvas_data()
        
        # Cria imagem base
        base_width = self._canvas.width
        base_height = self._canvas.height
        
        # Cria array numpy da imagem
        image_array = np.zeros((base_height, base_width, 3), dtype=np.uint8)
        
        for y in range(base_height):
            for x in range(base_width):
                color = canvas_data[y][x]
                image_array[y, x] = color
        
        # Converte para imagem PIL
        pil_image = Image.fromarray(image_array, 'RGB')
        
        # Redimensiona se necessário
        if self._pixel_size > 1:
            new_size = (
                base_width * self._pixel_size,
                base_height * self._pixel_size
            )
            pil_image = pil_image.resize(new_size, Image.NEAREST)
        
        return pil_image
    
    def save_png(self, filename: str, create_dirs: bool = True) -> None:
        """
        Salva a pixel art como arquivo PNG.
        
        Args:
            filename: Nome do arquivo (com ou sem extensão)
            create_dirs: Se True, cria diretórios necessários
        """
        # Garante extensão .png
        if not filename.lower().endswith('.png'):
            filename += '.png'
        
        # Cria diretórios se necessário
        if create_dirs:
            os.makedirs(os.path.dirname(filename) or '.', exist_ok=True)
        
        # Salva a imagem
        pil_image = self.to_pil_image()
        pil_image.save(filename, 'PNG')
        print(f"Pixel art salva como: {filename}")
    
    def save_gif(self, frames: List[PixelArtCanvas], filename: str, 
                duration: int = 100, create_dirs: bool = True) -> None:
        """
        Salva múltiplos canvas como GIF animado.
        
        Args:
            frames: Lista de canvas para animação
            filename: Nome do arquivo GIF
            duration: Duração de cada frame em ms
            create_dirs: Se True, cria diretórios necessários
        """
        if not frames:
            raise ValueError("Lista de frames não pode estar vazia")
        
        # Garante extensão .gif
        if not filename.lower().endswith('.gif'):
            filename += '.gif'
        
        # Cria diretórios se necessário
        if create_dirs:
            os.makedirs(os.path.dirname(filename) or '.', exist_ok=True)
        
        # Converte frames para imagens PIL
        pil_frames = []
        for frame in frames:
            temp_renderer = PixelArtRenderer(frame, self._pixel_size)
            pil_frames.append(temp_renderer.to_pil_image())
        
        # Salva como GIF animado
        pil_frames[0].save(
            filename,
            save_all=True,
            append_images=pil_frames[1:],
            duration=duration,
            loop=0
        )
        print(f"GIF animado salvo como: {filename}")
    
    def show_matplotlib(self, title: str = "Pixel Art") -> None:
        """
        Exibe a pixel art usando matplotlib.
        
        Args:
            title: Título da figura
        """
        canvas_data = self._canvas.get_canvas_data()
        
        # Converte para array numpy
        image_array = np.array(canvas_data, dtype=np.uint8)
        
        # Configura matplotlib
        fig, ax = plt.subplots(figsize=(10, 10))
        ax.imshow(image_array)
        ax.set_title(title)
        ax.axis('off')
        
        # Remove espaços em branco
        plt.tight_layout()
        plt.show()
    
    def get_stats(self) -> dict:
        """
        Retorna estatísticas da pixel art.
        
        Returns:
            Dicionário com estatísticas
        """
        canvas_data = self._canvas.get_canvas_data()
        
        # Conta cores únicas
        color_count = {}
        total_pixels = 0
        
        for row in canvas_data:
            for color in row:
                total_pixels += 1
                if color in color_count:
                    color_count[color] += 1
                else:
                    color_count[color] = 1
        
        return {
            'width': self._canvas.width,
            'height': self._canvas.height,
            'total_pixels': total_pixels,
            'unique_colors': len(color_count),
            'color_distribution': color_count,
            'pixel_size': self._pixel_size,
            'output_dimensions': (
                self._canvas.width * self._pixel_size,
                self._canvas.height * self._pixel_size
            )
        }


class BatchRenderer:
    """
    Renderizador para processamento em lote de múltiplas pixel arts.
    """
    
    def __init__(self, output_dir: str = "output"):
        """
        Inicializa o renderizador em lote.
        
        Args:
            output_dir: Diretório de saída
        """
        self._output_dir = output_dir
        os.makedirs(output_dir, exist_ok=True)
    
    def render_batch(self, canvases: List[Tuple[PixelArtCanvas, str]], 
                    pixel_size: int = 1) -> List[str]:
        """
        Renderiza múltiplos canvas em lote.
        
        Args:
            canvases: Lista de tuplas (canvas, nome_arquivo)
            pixel_size: Tamanho do pixel para todas as imagens
            
        Returns:
            Lista com caminhos dos arquivos salvos
        """
        saved_files = []
        
        for canvas, filename in canvases:
            renderer = PixelArtRenderer(canvas, pixel_size)
            output_path = os.path.join(self._output_dir, filename)
            renderer.save_png(output_path)
            saved_files.append(output_path)
        
        return saved_files
    
    def create_sprite_sheet(self, canvases: List[PixelArtCanvas], 
                          filename: str, cols: int = 4, 
                          pixel_size: int = 1, padding: int = 2) -> str:
        """
        Cria uma sprite sheet com múltiplos canvas.
        
        Args:
            canvases: Lista de canvas
            filename: Nome do arquivo de saída
            cols: Número de colunas na sprite sheet
            pixel_size: Tamanho do pixel
            padding: Espaçamento entre sprites
            
        Returns:
            Caminho do arquivo salvo
        """
        if not canvases:
            raise ValueError("Lista de canvas não pode estar vazia")
        
        # Calcula dimensões
        canvas_width = canvases[0].width * pixel_size
        canvas_height = canvases[0].height * pixel_size
        
        rows = (len(canvases) + cols - 1) // cols
        
        sheet_width = cols * canvas_width + (cols - 1) * padding
        sheet_height = rows * canvas_height + (rows - 1) * padding
        
        # Cria imagem da sprite sheet
        sprite_sheet = Image.new('RGB', (sheet_width, sheet_height), (0, 0, 0))
        
        for i, canvas in enumerate(canvases):
            row = i // cols
            col = i % cols
            
            # Renderiza canvas individual
            renderer = PixelArtRenderer(canvas, pixel_size)
            canvas_image = renderer.to_pil_image()
            
            # Calcula posição
            x = col * (canvas_width + padding)
            y = row * (canvas_height + padding)
            
            # Cola na sprite sheet
            sprite_sheet.paste(canvas_image, (x, y))
        
        # Salva sprite sheet
        output_path = os.path.join(self._output_dir, filename)
        if not output_path.lower().endswith('.png'):
            output_path += '.png'
        
        sprite_sheet.save(output_path)
        print(f"Sprite sheet salva como: {output_path}")
        
        return output_path