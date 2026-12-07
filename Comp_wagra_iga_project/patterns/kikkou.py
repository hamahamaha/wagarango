import math
def generate_kikkou_svg(bg_color, fg_color, rotation, scale):
    d, tile_w = 100.0, 100.0
    tile_h = d * 5.0 / 3.0
    stroke_w = d / 16.0
    
    def draw_hexagon(cx, cy):
        pts = [f"{cx + (d / 2) * math.cos((math.pi * 2 / 6) * i + math.pi / 2):.3f},{cy + (d / 2) * math.sin((math.pi * 2 / 6) * i + math.pi / 2):.3f}" for i in range(6)]
        return f'        <polygon points="{" ".join(pts)}" fill="none" stroke="{fg_color}" stroke-width="{stroke_w:.2f}" stroke-linejoin="miter" />'
        
    elements_str = "\n".join([draw_hexagon(0, 0), draw_hexagon(tile_w, 0), draw_hexagon(tile_w / 2, tile_h / 2), draw_hexagon(0, tile_h), draw_hexagon(tile_w, tile_h)])
    unique_id = f"kikkou_{bg_color[1:]}_{fg_color[1:]}_{rotation}_{str(scale).replace('.', '_')}"
    
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="100%" height="100%">
  <rect width="100%" height="100%" fill="{bg_color}" />
  <defs>
    <pattern id="{unique_id}" patternUnits="userSpaceOnUse" width="{tile_w}" height="{tile_h:.3f}" patternTransform="scale({scale}) rotate({rotation})">
{elements_str}
    </pattern>
  </defs>
  <rect width="100%" height="100%" fill="url(#{unique_id})" />
</svg>"""