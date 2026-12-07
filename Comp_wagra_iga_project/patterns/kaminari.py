def generate_kaminari_svg(bg_color, fg_color, rotation, scale):
    """
    Generates a repeating Kaminari (Lightning/Thunder Fretwork) pattern.
    Uses a calculated path array to draw the expanding angular spirals.
    """
    # 1. Hardcode line thickness (decoder sends rotation as the 3rd argument)
    line_thickness = 5
    
    # The base tile size is 50, with 'll' (spacing unit) as 10.
    ll = 10
    points = []
    
    # Calculate the exact vertices used in the loop
    for i in range(3):
        points.append(f"{-1 * ll * i},{-1 * ll * i}")
        points.append(f"{ll * (i + 1)},{-1 * ll * i}")
        points.append(f"{ll * (i + 1)},{ll * (i + 1)}")
        points.append(f"{-1 * ll * (i + 1)},{ll * (i + 1)}")
        
    # Join them into an SVG path data string
    path_d = "M " + " L ".join(points)

    # 2. Create the unique ID to prevent browser clashing
    unique_id = f"kaminari_{bg_color[1:]}_{fg_color[1:]}_{rotation}_{str(scale).replace('.', '_')}"

    # 3. Inject unique_id and apply rotate({rotation}) to the patternTransform
    svg_content = f"""<svg xmlns="http://www.w3.org/2000/svg" width="100%" height="100%">
  <defs>
    <pattern id="{unique_id}" patternUnits="userSpaceOnUse" width="50" height="50" patternTransform="scale({scale}) rotate({rotation})">
      <rect width="50" height="50" fill="{bg_color}" />
      
      <g fill="none" stroke="{fg_color}" stroke-width="{line_thickness}" stroke-linecap="square" stroke-linejoin="miter">
        <path transform="translate(0,0)" d="{path_d}" />
        <path transform="translate(50,0)" d="{path_d}" />
        <path transform="translate(0,50)" d="{path_d}" />
        <path transform="translate(50,50)" d="{path_d}" />
      </g>
    </pattern>
  </defs>

  <rect width="100%" height="100%" fill="url(#{unique_id})" />
</svg>"""
    
    return svg_content

# --- Execution Block ---
if __name__ == "__main__":
    # Test values using the pink and white theme
    test_svg = generate_kaminari_svg(
        bg_color="#ffffff",     # White
        fg_color="#f09199",     # Peach/Pink
        rotation=30,            # Rotation instead of line thickness
        scale=1.5               # 1.5x size multiplier
    )
    
    filename = "kaminari.svg"
    with open(filename, "w", encoding="utf-8") as file:
        file.write(test_svg)
    print(f"Successfully generated {filename}! Open it in any web browser to view.")