def generate_kagasuri_svg(bg_color, fg_color, skewness, scale):
    skew_angle = (skewness / 100.0) * 45.0
    unique_id = f"kagasuri_{bg_color[1:]}_{fg_color[1:]}_{skewness}_{str(scale).replace('.', '_')}"
    cross_id = f"cross_{unique_id}"
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="100%" height="100%">
  <defs>
    <g id="{cross_id}" fill="{fg_color}">
      <polygon points="-25,0 0,-1.6 25,0 0,1.6" />
      <polygon points="0,-25 1.6,0 0,25 -1.6,0" />
    </g>
    <pattern id="{unique_id}" patternUnits="userSpaceOnUse" width="100" height="100" patternTransform="scale({scale})">
      <rect width="100" height="100" fill="{bg_color}" />
      <use href="#{cross_id}" transform="translate(0, 0) skewX({skew_angle})" />
      <use href="#{cross_id}" transform="translate(100, 0) skewX({skew_angle})" />
      <use href="#{cross_id}" transform="translate(50, 50) skewX({skew_angle})" />
      <use href="#{cross_id}" transform="translate(0, 100) skewX({skew_angle})" />
      <use href="#{cross_id}" transform="translate(100, 100) skewX({skew_angle})" />
    </pattern>
  </defs>
  <rect width="100%" height="100%" fill="url(#{unique_id})" />
</svg>"""