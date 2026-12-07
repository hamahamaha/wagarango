def generate_kuginuki_svg(bg_color, fg_color, rotation, scale):
    tile_size, stroke_w = 100, 1.5
    outer_pts, inner_pts = "50,0 100,50 50,100 0,50", "50,25 75,50 50,75 25,50"
    unique_id = f"kuginuki_{bg_color[1:]}_{fg_color[1:]}_{rotation}_{str(scale).replace('.', '_')}"
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="100%" height="100%">
  <rect width="100%" height="100%" fill="{bg_color}" />
  <defs>
    <pattern id="{unique_id}" patternUnits="userSpaceOnUse" width="{tile_size}" height="{tile_size}" patternTransform="scale({scale}) rotate({rotation})">
      <polygon points="{outer_pts}" fill="{fg_color}" stroke="{fg_color}" stroke-width="{stroke_w}" stroke-linejoin="miter" />
      <polygon points="{inner_pts}" fill="{bg_color}" stroke="{fg_color}" stroke-width="{stroke_w}" stroke-linejoin="miter" />
    </pattern>
  </defs>
  <rect width="100%" height="100%" fill="url(#{unique_id})" />
</svg>"""