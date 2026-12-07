def generate_higaki_svg(bg_color, fg_color, skewness, scale):
    """
    Generates a repeating Higaki (Cypress Fence) pattern.
    """
    skew_angle = (skewness / 100.0) * 45.0
    stroke_width = 3.0
    
    d = 28.28427
    h_d = d / 2
    
    rects_svg = ""
    for i in range(3):
        for j in range(-1, 2):
            dy = 0 if i % 2 == 0 else 20
            x, y = i * 40, j * 40 + dy
            if 0 <= x <= 80 and -20 <= y <= 60:
                r = -45 if i % 2 == 0 else 45
                rects_svg += f'        <rect x="{-h_d:.3f}" y="{-d:.3f}" width="{d:.3f}" height="{d*2:.3f}" transform="translate({x},{y}) rotate({r})" />\n'
                
    # Create a 100% unique ID for this specific combination
    unique_id = f"higaki_{bg_color[1:]}_{fg_color[1:]}_{skewness}_{str(scale).replace('.', '_')}"

    svg_content = f"""<svg xmlns="http://www.w3.org/2000/svg" width="100%" height="100%">
  <rect width="100%" height="100%" fill="{bg_color}" />
  <defs>
    <pattern id="{unique_id}" patternUnits="userSpaceOnUse" width="80" height="40" patternTransform="scale({scale}) skewX({skew_angle})">
      <rect width="80" height="40" fill="{bg_color}" />
      <g fill="none" stroke="{fg_color}" stroke-width="{stroke_width}" stroke-linejoin="miter">
{rects_svg}      </g>
    </pattern>
  </defs>
  <rect width="100%" height="100%" fill="url(#{unique_id})" />
</svg>"""
    return svg_content