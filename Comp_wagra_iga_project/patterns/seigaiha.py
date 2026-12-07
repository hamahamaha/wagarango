def generate_seigaiha_svg(bg_color, fg_color, rotation, scale):
    tile_w = 100
    tile_h = 50

    def create_concentric_circles(cx, cy):
        c_str = ""
        for i in range(4, 0, -1):
            diameter = (i * 100) / 4
            radius = diameter / 2
            stroke_weight = 5
            c_str += f'        <circle cx="{cx}" cy="{cy}" r="{radius}" fill="{fg_color}" stroke="{bg_color}" stroke-width="{stroke_weight}" />\n'
        
        point_diameter = 5
        point_radius = point_diameter / 2
        c_str += f'        <circle cx="{cx}" cy="{cy}" r="{point_radius}" fill="{bg_color}" />\n'
        return c_str

    circles = ""
    for cy in [-50, -25, 0, 25, 50, 75, 100]:
        j = cy - 50
        if j % 50 != 0:
            cxs = [-100, 0, 100, 200]
        else:
            cxs = [-50, 50, 150]
        for cx in cxs:
            circles += create_concentric_circles(cx, cy)
            
    unique_id = f"seigaiha_{bg_color[1:]}_{fg_color[1:]}_{rotation}_{str(scale).replace('.', '_')}"

    svg_content = f"""<svg xmlns="http://www.w3.org/2000/svg" width="100%" height="100%">
  <rect width="100%" height="100%" fill="{bg_color}" />
  <defs>
    <pattern id="{unique_id}" patternUnits="userSpaceOnUse" width="{tile_w}" height="{tile_h}" patternTransform="scale({scale}) rotate({rotation})">
      <rect width="{tile_w}" height="{tile_h}" fill="{bg_color}" />
      <g> {circles}      </g>
    </pattern>
  </defs>
  <rect width="100%" height="100%" fill="url(#{unique_id})" />
</svg>"""
    return svg_content