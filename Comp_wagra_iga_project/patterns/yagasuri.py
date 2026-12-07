def generate_yagasuri_svg(bg_color, fg_color, rotation, scale):
    block = 40.0
    r = block / 4.0
    tile_w = block
    tile_h = block * 2
    stroke_w = 1.5

    def draw_arrow(x, y, is_bg):
        fill_col = bg_color if is_bg else fg_color
        line_col = fg_color if is_bg else bg_color
        pts = f"{x - r},{y - r} {x},{y} {x + r},{y - r} {x + r},{y + block - r} {x},{y + block} {x - r},{y + block - r}"
        poly = f'        <polygon points="{pts}" fill="{fill_col}" />'
        line = f'        <line x1="{x}" y1="{y}" x2="{x}" y2="{y + block}" stroke="{line_col}" stroke-width="{stroke_w}" />'
        return f"{poly}\n{line}"

    elements = []
    for j in range(int(-block), int(tile_h + block) + 1, int(block)):
        for i in range(int(-block/2), int(tile_w + block/2) + 1, int(block/2)):
            is_bg = ((i % int(block)) * 2) == (j % int(block * 2))
            elements.append(draw_arrow(i, j, is_bg))
            
    elements_str = "\n".join(elements)
    unique_id = f"yagasuri_{bg_color[1:]}_{fg_color[1:]}_{rotation}_{str(scale).replace('.', '_')}"

    svg_content = f"""<svg xmlns="http://www.w3.org/2000/svg" width="100%" height="100%">
  <rect width="100%" height="100%" fill="{bg_color}" />
  <defs>
    <pattern id="{unique_id}" patternUnits="userSpaceOnUse" width="{tile_w}" height="{tile_h}" patternTransform="scale({scale}) rotate({rotation})">
{elements_str}
    </pattern>
  </defs>
  <rect width="100%" height="100%" fill="url(#{unique_id})" />
</svg>"""
    return svg_content