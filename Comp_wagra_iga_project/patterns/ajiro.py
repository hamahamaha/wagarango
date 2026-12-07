def generate_ajiro_svg(bg_color, fg_color, rotation, scale):
    block, margin = 40.0, 4.0
    parts = (block - margin * 4) / 3.0
    tile_size = block * 2.0
    elements = []
    
    def add_vertical(ox, oy):
        for i in range(3):
            elements.append(f'        <rect x="{ox + (parts * i) + (margin * (i + 1))}" y="{oy}" width="{parts}" height="{block}" fill="{fg_color}" />\n')
    def add_horizontal(ox, oy):
        for i in range(3):
            elements.append(f'        <rect x="{ox}" y="{oy + (parts * i) + (margin * (i + 1))}" width="{block}" height="{parts}" fill="{fg_color}" />\n')
            
    add_vertical(0, 0)
    add_horizontal(block, 0)
    add_horizontal(0, block)
    add_vertical(block, block)
    
    unique_id = f"ajiro_{bg_color[1:]}_{fg_color[1:]}_{rotation}_{str(scale).replace('.', '_')}"
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="100%" height="100%">
  <rect width="100%" height="100%" fill="{bg_color}" />
  <defs>
    <pattern id="{unique_id}" patternUnits="userSpaceOnUse" width="{tile_size}" height="{tile_size}" patternTransform="scale({scale}) rotate({rotation})">
{"".join(elements)}    </pattern>
  </defs>
  <rect width="100%" height="100%" fill="url(#{unique_id})" />
</svg>"""