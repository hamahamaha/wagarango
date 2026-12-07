def generate_hishi_svg(bg_color, fg_color, rotation, scale):
    """
    Generates a repeating hishi (lattice/grid) pattern.
    """
    # 1. Hardcode the thickness since the decoder passes 'rotation'
    line_thickness = 2
    
    # 2. Create the unique ID to prevent browser clashing
    unique_id = f"hishi_{bg_color[1:]}_{fg_color[1:]}_{rotation}_{str(scale).replace('.', '_')}"

    # 3. Inject unique_id and apply rotate({rotation}) to the patternTransform
    svg_content = f"""<svg xmlns="http://www.w3.org/2000/svg" width="100%" height="100%">
  <defs>
    <pattern id="{unique_id}" patternUnits="userSpaceOnUse" width="20" height="20" patternTransform="scale({scale}) rotate({rotation})">
      <rect width="20" height="20" fill="{bg_color}" />
      <path d="M 10,0 L 10,20 M 0,10 L 20,10" stroke="{fg_color}" stroke-width="{line_thickness}" fill="none" />
    </pattern>
  </defs>
  <rect width="100%" height="100%" fill="url(#{unique_id})" />
</svg>"""
    return svg_content

# --- Execution Block ---
if __name__ == "__main__":
    test_svg = generate_hishi_svg(
        bg_color="#FFFFFF",     # White
        fg_color="#2C3E50",     # Dark Blue/Grey
        rotation=30,            # Replaced line_thickness with rotation
        scale=1.5               # 1.5x size
    )
    
    filename = "hishi.svg"
    with open(filename, "w", encoding="utf-8") as file:
        file.write(test_svg)
    print(f"Successfully generated {filename}! Open it in any web browser to view.")