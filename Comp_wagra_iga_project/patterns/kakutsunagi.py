def generate_kakutsunagi_svg(bg_color, fg_color, rotation, scale):
    """
    Generates a repeating Kakutsunagi (interlocking squares/horn connection) pattern.
    Uses layered stroke paths and cutouts to achieve the classic over/under woven effect.
    """
    # 1. Hardcode the thickness since the decoder passes 'rotation' as the 3rd argument
    line_thickness = 3
    cutout_thickness = line_thickness + 3

    # 2. Create the unique ID to prevent browser clashing
    unique_id = f"kakutsunagi_{bg_color[1:]}_{fg_color[1:]}_{rotation}_{str(scale).replace('.', '_')}"

    # 3. Inject the unique_id, and add rotate({rotation}) to the patternTransform
    svg_content = f"""<svg xmlns="http://www.w3.org/2000/svg" width="100%" height="100%">
  <defs>
    <pattern id="{unique_id}" patternUnits="userSpaceOnUse" width="40" height="40" patternTransform="scale({scale}) rotate({rotation})">
      <rect width="40" height="40" fill="{bg_color}" />

      <g fill="none" stroke="{fg_color}" stroke-width="{line_thickness}" stroke-linejoin="miter">
        <path d="M 6,0 L 6,14 L 34,14 L 34,0" />
        <path d="M 6,40 L 6,26 L 34,26 L 34,40" />
        <path d="M 0,6 L 14,6 L 14,34 L 0,34" />
        <path d="M 40,6 L 26,6 L 26,34 L 40,34" />
      </g>

      <g fill="none" stroke="{bg_color}" stroke-width="{cutout_thickness}" stroke-linecap="butt">
        <path d="M 2,6 L 10,6 M 10,14 L 18,14 M 22,26 L 30,26 M 30,34 L 38,34" />
        <path d="M 34,2 L 34,10 M 26,10 L 26,18 M 14,22 L 14,30 M 6,30 L 6,38" />
      </g>

      <g fill="none" stroke="{fg_color}" stroke-width="{line_thickness}" stroke-linecap="butt">
        <path d="M 2,6 L 10,6 M 10,14 L 18,14 M 22,26 L 30,26 M 30,34 L 38,34" />
        <path d="M 34,2 L 34,10 M 26,10 L 26,18 M 14,22 L 14,30 M 6,30 L 6,38" />
      </g>
    </pattern>
  </defs>

  <rect width="100%" height="100%" fill="url(#{unique_id})" />
</svg>"""
    return svg_content

# --- Execution Block ---
if __name__ == "__main__":
    test_svg = generate_kakutsunagi_svg(
        bg_color="#001845",     
        fg_color="#9ef01a",     
        rotation=30,            # Changed to rotation to match decoder
        scale=1.5               
    )
    
    filename = "kakutsunagi.svg"
    with open(filename, "w", encoding="utf-8") as file:
        file.write(test_svg)
    print(f"Successfully generated {filename}! Open it in any web browser to view.")