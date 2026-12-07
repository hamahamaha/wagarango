def generate_chidori_svg(bg_color, fg_color, line_thickness, scale):
    unique_id = f"chidori_{bg_color[1:]}_{fg_color[1:]}_{line_thickness}_{str(scale).replace('.', '_')}"
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="100%" height="100%">
  <defs>
    <pattern id="{unique_id}" patternUnits="userSpaceOnUse" width="40" height="40" patternTransform="scale({scale})">
      <rect width="40" height="40" fill="{bg_color}" />
      <g fill="{fg_color}">
        <rect x="0" y="0" width="20" height="20" />
        <polygon points="20,0 26.667,0 20,6.667" />
        <polygon points="40,0 40,10 30,20 20,20" />
        <polygon points="10,20 20,20 0,40 0,30" />
        <polygon points="20,33.333 20,40 13.333,40" />
      </g>
    </pattern>
  </defs>
  <rect width="100%" height="100%" fill="url(#{unique_id})" />
</svg>"""