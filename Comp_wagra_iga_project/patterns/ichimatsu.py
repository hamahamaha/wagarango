def generate_ichimatsu_svg(bg_color, fg_color, skewness, scale):
    skew_angle = (skewness / 100.0) * 45.0
    unique_id = f"ichimatsu_{bg_color[1:]}_{fg_color[1:]}_{skewness}_{str(scale).replace('.', '_')}"
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="100%" height="100%">
  <rect width="100%" height="100%" fill="{bg_color}" />
  <defs>
    <pattern id="{unique_id}" patternUnits="userSpaceOnUse" width="20" height="20" patternTransform="scale({scale}) skewX({skew_angle})">
      <rect width="20" height="20" fill="{bg_color}" />
      <rect x="0" y="0" width="10" height="10" fill="{fg_color}" />
      <rect x="10" y="10" width="10" height="10" fill="{fg_color}" />
    </pattern>
  </defs>
  <rect width="100%" height="100%" fill="url(#{unique_id})" />
</svg>"""