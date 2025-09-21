"""
Módulo principal com interface CLI e exemplos de uso.
"""
import argparse
import sys
from pathlib import Path

from pyxels.vector2 import Vector2D
from pyxels.pixel_art import PixelArtCanvas, PixelArtGenerator
from pyxels.colors import ColorPalette
from pyxels.renderer import PixelArtRenderer, BatchRenderer


def create_sample_art() -> PixelArtCanvas:
    """Cria um exemplo de pixel art."""
    # Canvas 64x64 com paleta retro
    canvas = PixelArtCanvas(64, 64, ColorPalette())
    
    # Gera mandala
    PixelArtGenerator.generate_mandala(canvas, layers=4, symmetry=6)
    
    # Adiciona alguns elementos geométricos
    PixelArtGenerator.generate_geometric_pattern(
        canvas, "circles", density=0.1
    )
    
    return canvas


def create_animated_sample() -> list:
    """Cria frames para um exemplo animado."""
    frames = []
    
    for i in range(8):
        canvas = PixelArtCanvas(32, 32, ColorPalette())
        
        # Círculo que se expande
        center = Vector2D(16, 16)
        radius = 3 + i * 2
        canvas.draw_circle(center, radius, filled=True)
        
        # Triângulos rotativos
        angle_offset = (i * 45) * 3.14159 / 180
        for j in range(3):
            angle = (j * 120 * 3.14159 / 180) + angle_offset
            point = center + Vector2D(
                15 * (0.7 ** 0.5) * (angle / 3.14159),
                15 * (0.7 ** 0.5) * (angle / 3.14159)
            ).rotate(angle)
            canvas.draw_circle(point, 2, filled=True)
        
        frames.append(canvas)
    
    return frames


def main():
    """Função principal da CLI."""
    parser = argparse.ArgumentParser(description="Gerador de Pixel Art")
    parser.add_argument(
        "--output", "-o", 
        default="output/sample.png",
        help="Caminho do arquivo de saída"
    )
    parser.add_argument(
        "--width", "-w", 
        type=int, default=64,
        help="Largura do canvas"
    )
    parser.add_argument(
        "--height", "-ht", 
        type=int, default=64,
        help="Altura do canvas"
    )
    parser.add_argument(
        "--pixel-size", "-ps",
        type=int, default=8,
        help="Tamanho de cada pixel na imagem final"
    )
    parser.add_argument(
        "--pattern", "-p",
        choices=["mandala", "geometric", "animated"],
        default="mandala",
        help="Tipo de padrão a gerar"
    )
    parser.add_argument(
        "--palette",
        choices=["retro", "monochrome", "gradient", "hue"],
        default="retro",
        help="Tipo de paleta de cores"
    )
    
    args = parser.parse_args()
    
    try:
        # Configura paleta
        if args.palette == "retro":
            palette = ColorPalette()
        elif args.palette == "monochrome":
            palette = ColorPalette(ColorPalette.MONOCHROME_PALETTE)
        elif args.palette == "gradient":
            palette = ColorPalette.generate_gradient_palette(
                (255, 0, 0), (0, 0, 255), 8
            )
        else:  # hue
            palette = ColorPalette.generate_hue_palette()
        
        if args.pattern == "animated":
            # Cria animação
            frames = create_animated_sample()
            renderer = PixelArtRenderer(frames[0], args.pixel_size)
            
            output_path = args.output
            if not output_path.lower().endswith('.gif'):
                output_path = output_path.replace('.png', '.gif')
            
            renderer.save_gif(frames, output_path, duration=200)
            
        else:
            # Cria canvas
            canvas = PixelArtCanvas(args.width, args.height, palette)
            
            if args.pattern == "mandala":
                PixelArtGenerator.generate_mandala(canvas)
            elif args.pattern == "geometric":
                PixelArtGenerator.generate_geometric_pattern(
                    canvas, "triangles", density=0.3
                )
            
            # Renderiza e salva
            renderer = PixelArtRenderer(canvas, args.pixel_size)
            renderer.save_png(args.output)
            
            # Mostra estatísticas
            stats = renderer.get_stats()
            print(f"\\nEstatísticas:")
            print(f"Dimensões: {stats['width']}x{stats['height']}")
            print(f"Cores únicas: {stats['unique_colors']}")
            print(f"Tamanho final: {stats['output_dimensions'][0]}x{stats['output_dimensions'][1]}")
        
        print("\\nPixel art gerada com sucesso!")
        
    except Exception as e:
        print(f"Erro: {e}", file=sys.stderr)
        return 1
    
    return 0


if __name__ == "__main__":
    sys.exit(main())