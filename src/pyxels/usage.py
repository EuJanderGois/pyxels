"""
Exemplos básicos de uso da biblioteca pixel art generator.
"""
import math
from pyxels.vector2 import Vector2D
from pyxels.pixel_art import PixelArtCanvas, PixelArtGenerator
from pyxels.colors import ColorPalette
from pyxels.renderer import PixelArtRenderer, BatchRenderer


def example_basic_shapes():
    """Exemplo com formas básicas."""
    print("Gerando exemplo com formas básicas...")
    
    canvas = PixelArtCanvas(50, 50, ColorPalette())
    
    # Círculo
    canvas.draw_circle(Vector2D(15, 15), 8, filled=True)
    
    # Triângulo
    vertices = [
        Vector2D(35, 10),
        Vector2D(25, 25),
        Vector2D(45, 25)
    ]
    canvas.draw_polygon(vertices, filled=True)
    
    # Linha diagonal
    canvas.draw_line(Vector2D(5, 35), Vector2D(45, 45))
    
    # Renderiza
    renderer = PixelArtRenderer(canvas, pixel_size=10)
    renderer.save_png("output/basic_shapes.png")
    print("Salvo como: output/basic_shapes.png")


def example_custom_palette():
    """Exemplo com paleta personalizada."""
    print("Gerando exemplo com paleta personalizada...")
    
    # Paleta azul/verde
    custom_colors = [
        (13, 43, 69),    # Azul escuro
        (32, 87, 100),   # Azul médio
        (87, 204, 153),  # Verde água
        (128, 237, 153), # Verde claro
        (199, 249, 204)  # Verde muito claro
    ]
    palette = ColorPalette(custom_colors)
    
    canvas = PixelArtCanvas(60, 60, palette, background_color=(13, 43, 69))
    
    # Gera mandala com paleta personalizada
    PixelArtGenerator.generate_mandala(canvas, layers=5, symmetry=8)
    
    renderer = PixelArtRenderer(canvas, pixel_size=8)
    renderer.save_png("output/custom_palette.png")
    print("Salvo como: output/custom_palette.png")


def example_animated_rotation():
    """Exemplo de animação com rotação."""
    print("Gerando animação com rotação...")
    
    frames = []
    for i in range(16):
        canvas = PixelArtCanvas(40, 40, ColorPalette())
        center = Vector2D(20, 20)
        
        # Ângulo de rotação
        angle = (i * 22.5) * math.pi / 180
        
        # Quadrado rotativo
        size = 8
        corners = [
            Vector2D(-size, -size),
            Vector2D(size, -size), 
            Vector2D(size, size),
            Vector2D(-size, size)
        ]
        
        # Rotaciona e translada
        rotated_corners = [corner.rotate(angle) + center for corner in corners]
        canvas.draw_polygon(rotated_corners, filled=True)
        
        # Círculos orbitais
        for j in range(4):
            orbit_angle = angle + (j * math.pi / 2)
            orbit_pos = center + Vector2D(
                15 * math.cos(orbit_angle),
                15 * math.sin(orbit_angle)
            )
            canvas.draw_circle(orbit_pos, 2, filled=True)
        
        frames.append(canvas)
    
    renderer = PixelArtRenderer(frames[0], pixel_size=12)
    renderer.save_gif(frames, "output/rotation_animation.gif", duration=100)
    print("Salvo como: output/rotation_animation.gif")


def example_batch_processing():
    """Exemplo de processamento em lote."""
    print("Gerando múltiplas imagens em lote...")
    
    canvases_to_render = []
    
    # Gera diferentes padrões
    patterns = ["triangles", "circles", "lines"]
    
    for i, pattern in enumerate(patterns):
        canvas = PixelArtCanvas(32, 32, ColorPalette())
        PixelArtGenerator.generate_geometric_pattern(
            canvas, pattern, density=0.4
        )
        canvases_to_render.append((canvas, f"pattern_{pattern}.png"))
    
    # Processa em lote
    batch_renderer = BatchRenderer("output/batch")
    saved_files = batch_renderer.render_batch(canvases_to_render, pixel_size=15)
    
    print(f"Salvos {len(saved_files)} arquivos em lote:")
    for file in saved_files:
        print(f"  - {file}")
    
    # Cria sprite sheet
    canvases_only = [canvas for canvas, _ in canvases_to_render]
    sprite_path = batch_renderer.create_sprite_sheet(
        canvases_only, "patterns_sprite_sheet.png", cols=3, pixel_size=10
    )
    print(f"Sprite sheet: {sprite_path}")


def example_noise_and_effects():
    """Exemplo com ruído e efeitos."""
    print("Gerando exemplo com efeitos de ruído...")
    
    canvas = PixelArtCanvas(48, 48, ColorPalette())
    
    # Base geométrica
    PixelArtGenerator.generate_mandala(canvas, layers=3, symmetry=6)
    
    # Função de ruído customizada (padrão xadrez)
    def checkerboard_noise(pos: Vector2D) -> float:
        x, y = pos.to_int_tuple()
        return 0.3 if (x + y) % 4 == 0 else 0.0
    
    # Aplica ruído
    canvas.apply_noise(intensity=0.2, noise_function=checkerboard_noise)
    
    renderer = PixelArtRenderer(canvas, pixel_size=12)
    renderer.save_png("output/noise_effects.png")
    
    # Mostra estatísticas
    stats = renderer.get_stats()
    print(f"Imagem gerada com {stats['unique_colors']} cores únicas")
    print("Salvo como: output/noise_effects.png")


def example_vector_operations():
    """Exemplo demonstrando operações vetoriais."""
    print("Exemplo de operações vetoriais...")
    
    canvas = PixelArtCanvas(60, 60, ColorPalette())
    center = Vector2D(30, 30)
    
    # Vetores base
    v1 = Vector2D(20, 0)
    v2 = Vector2D(0, 20)
    
    # Desenha vetores base
    canvas.draw_line(center, center + v1)  # Vermelho
    canvas.draw_line(center, center + v2)  # Verde
    
    # Soma vetorial
    v_sum = v1 + v2
    canvas.draw_line(center, center + v_sum)  # Azul
    
    # Produto vetorial (perpendicular)
    v_perp = Vector2D(-v1.y, v1.x).normalize() * 15
    canvas.draw_line(center, center + v_perp)
    
    # Rotações do vetor base
    for i in range(8):
        angle = (i * 45) * math.pi / 180
        v_rot = v1.rotate(angle)
        end_point = center + v_rot
        canvas.draw_line(center, end_point)
        canvas.draw_circle(end_point, 2, filled=True)
    
    renderer = PixelArtRenderer(canvas, pixel_size=8)
    renderer.save_png("output/vector_operations.png")
    print("Salvo como: output/vector_operations.png")


if __name__ == "__main__":
    import os
    
    # Cria diretório de saída
    os.makedirs("output", exist_ok=True)
    os.makedirs("output/batch", exist_ok=True)
    
    print("Executando exemplos do Pixel Art Generator...")
    print("=" * 50)
    
    # Executa todos os exemplos
    example_basic_shapes()
    example_custom_palette() 
    example_animated_rotation()
    example_batch_processing()
    example_noise_and_effects()
    example_vector_operations()
    
    print("=" * 50)
    print("Todos os exemplos foram gerados com sucesso!")
    print("Verifique a pasta 'output' para ver os resultados.")