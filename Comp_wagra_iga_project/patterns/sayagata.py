def generate_sayagata_svg(bg_color, fg_color, skewness, scale):
    adjusted_scale = scale * 0.2
    skew_angle = (skewness / 100.0) * 45.0
    unique_id = f"sayagata_{bg_color[1:]}_{fg_color[1:]}_{skewness}_{str(scale).replace('.', '_')}"
    block_id = f"block_{unique_id}"
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="100%" height="100%">
  <rect width="100%" height="100%" fill="{bg_color}" />
  <defs>
    <g id="{block_id}" fill="{fg_color}">
      <rect x="30" y="10" width="60" height="20" />
      <rect x="50" y="30" width="20" height="20" />
      <rect x="30" y="50" width="20" height="20" />
      <rect x="10" y="70" width="60" height="20" />
      <rect x="0" y="0" width="10" height="90" />
      <rect x="90" y="10" width="10" height="90" />
    </g>
    <pattern id="{unique_id}" patternUnits="userSpaceOnUse" width="200" height="200" patternTransform="scale({adjusted_scale}) rotate(45) skewX({skew_angle})">
      <use href="#{block_id}" x="0" y="0" />
      <use href="#{block_id}" transform="translate(200, 0) scale(-1, 1)" />
      <use href="#{block_id}" transform="translate(0, 200) scale(1, -1)" />
      <use href="#{block_id}" transform="translate(200, 200) scale(-1, -1)" />
    </pattern>
  </defs>
  <rect width="100%" height="100%" fill="url(#{unique_id})" />
</svg>"""