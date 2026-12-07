def generate_shippo_svg(bg_color, fg_color, skewness, scale):
    d, r = 100.0, 50.0
    stroke_width = d / 20.0
    skew_angle = (skewness / 100.0) * 45.0
    circles_svg = ""
    
    for i in range(-1, 3):
        for j in range(-1, 3):
            cx1, cy1 = i * d, j * d
            if -50 <= cx1 <= 150 and -50 <= cy1 <= 150:
                circles_svg += f'        <circle cx="{cx1}" cy="{cy1}" r="{r}" />\n'
            cx2, cy2 = i * d - r, j * d - r
            if -50 <= cx2 <= 150 and -50 <= cy2 <= 150:
                circles_svg += f'        <circle cx="{cx2}" cy="{cy2}" r="{r}" />\n'
                
    unique_id = f"shippo_{bg_color[1:]}_{fg_color[1:]}_{skewness}_{str(scale).replace('.', '_')}"
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="100%" height="100%">
  <rect width="100%" height="100%" fill="{bg_color}" />
  <defs>
    <pattern id="{unique_id}" patternUnits="userSpaceOnUse" width="{d}" height="{d}" patternTransform="scale({scale}) skewX({skew_angle})">
      <g fill="none" stroke="{fg_color}" stroke-width="{stroke_width}">
{circles_svg}      </g>
    </pattern>
  </defs>
  <rect width="100%" height="100%" fill="url(#{unique_id})" />
</svg>"""