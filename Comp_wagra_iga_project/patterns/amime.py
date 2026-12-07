import math
def generate_amime_svg(bg_color, fg_color, rotation, scale):
    tile_w, tile_h = 100, 133.333
    stroke_width = 100 / 24
    lines = ""
    
    def create_wave_polyline(cy, dx_is_pi):
        pts = []
        dx = math.pi if dx_is_pi else 0
        for i in range(51):
            x = (i / 50) * 100
            y = cy + (100 / 3) * math.cos(2 * math.pi * (i / 50) + dx)
            pts.append(f"{x:.2f},{y:.2f}")
        return f'        <polyline points="{" ".join(pts)}" fill="none" stroke="{fg_color}" stroke-width="{stroke_width:.2f}" stroke-linecap="round" stroke-linejoin="round" />\n'
        
    lines += create_wave_polyline(-33.333, True)
    lines += create_wave_polyline(33.333, False)
    lines += create_wave_polyline(100.0, True)
    lines += create_wave_polyline(166.666, False)
    
    unique_id = f"amime_{bg_color[1:]}_{fg_color[1:]}_{rotation}_{str(scale).replace('.', '_')}"
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="100%" height="100%">
  <rect width="100%" height="100%" fill="{bg_color}" />
  <defs>
    <pattern id="{unique_id}" patternUnits="userSpaceOnUse" width="{tile_w}" height="{tile_h:.3f}" patternTransform="scale({scale}) rotate({rotation})">
      <g> {lines}      </g>
    </pattern>
  </defs>
  <rect width="100%" height="100%" fill="url(#{unique_id})" />
</svg>"""