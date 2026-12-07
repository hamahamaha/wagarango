import math

def generate_kagome_svg(bg_color, fg_color, rotation, scale):
    """
      (Kagome): 4
    """
    a = 40.0
    h = a * math.sqrt(3) / 2
    tile_w = a
    tile_h = h * 2
    stroke_w = 2.5

    def draw_hexagram(cx, cy):
        up_pts = f"{cx},{cy - h*2/3} {cx + a/2},{cy + h/3} {cx - a/2},{cy + h/3}"
        down_pts = f"{cx},{cy + h*2/3} {cx + a/2},{cy - h/3} {cx - a/2},{cy - h/3}"
        return (f'        <polygon points="{up_pts}" fill="none" stroke="{fg_color}" stroke-width="{stroke_w}" />\n'
                f'        <polygon points="{down_pts}" fill="none" stroke="{fg_color}" stroke-width="{stroke_w}" />\n')

    elements = [
        draw_hexagram(0, 0),
        draw_hexagram(tile_w, 0),
        draw_hexagram(tile_w / 2, tile_h / 2),
        draw_hexagram(0, tile_h),
        draw_hexagram(tile_w, tile_h)
    ]
    
    # Create a 100% unique ID for this specific combination to prevent browser clashing
    unique_id = f"kagome_{bg_color[1:]}_{fg_color[1:]}_{rotation}_{str(scale).replace('.', '_')}"

    svg_content = f"""<svg xmlns="http://www.w3.org/2000/svg" width="100%" height="100%">
  <rect width="100%" height="100%" fill="{bg_color}" />
  <defs>
    <pattern id="{unique_id}" patternUnits="userSpaceOnUse" width="{tile_w}" height="{tile_h:.3f}" patternTransform="scale({scale}) rotate({rotation})">
{"".join(elements)}
    </pattern>
  </defs>
  <rect width="100%" height="100%" fill="url(#{unique_id})" />
</svg>"""
    return svg_content