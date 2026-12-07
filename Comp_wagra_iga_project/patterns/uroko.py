def generate_uroko_svg(bg_color, fg_color, line_thickness, scale):
    unique_id = f"uroko_{bg_color[1:]}_{fg_color[1:]}_{line_thickness}_{str(scale).replace('.', '_')}"
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="100%" height="100%">
  <defs>
    <pattern id="{unique_id}" patternUnits="userSpaceOnUse" width="20" height="34.64" patternTransform="scale({scale})">
      <rect width="20" height="34.64" fill="{bg_color}" />
      <polygon points="10,0 20,17.32 0,17.32" fill="{fg_color}" />
      <polygon points="0,17.32 10,34.64 -10,34.64" fill="{fg_color}" />
      <polygon points="20,17.32 30,34.64 10,34.64" fill="{fg_color}" />
    </pattern>
  </defs>
  <rect width="100%" height="100%" fill="url(#{unique_id})" />
</svg>"""