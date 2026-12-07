import math

def generate_asanoha_svg(bg_color, fg_color, rotation, scale):
    """
    Generates a repeating Asanoha (Hemp Leaf) pattern.
    The rotation parameter now physically spins the entire pattern, 
    maintaining perfect geometric symmetry without skewing.
    """
    
    # d corresponds to the width of one hexagonal unit
    d = 100.0
    h = d * math.sqrt(3) # Height of the repeating tile
    l = d / math.sqrt(3) # Length from center to vertex
    
    # Calculate the 3 points for the top-pointing triangle cluster
    pts_A = []
    for i in range(3):
        r = (2 * math.pi / 3) * i + (math.pi / 6)
        pts_A.append((l * math.cos(r), l * math.sin(r)))
        
    # Calculate the 3 points for the bottom-pointing triangle cluster
    pts_B = []
    for i in range(3):
        r = (2 * math.pi / 3) * i + (math.pi / 6) + math.pi
        pts_B.append((l * math.cos(r), l * math.sin(r)))

    # --- SKEW REMOVED: Centers are now perfectly locked to 0 for perfect symmetry ---
    cx = 0
    cy = 0

    def draw_cluster(tx, ty, pts, skew_dir):
        c_x = cx * skew_dir
        c_y = cy * skew_dir
        p1, p2, p3 = pts[0], pts[1], pts[2]
        # Replicates the 3 triangles meeting at the center point
        return (f'M {p1[0]+tx:.3f},{p1[1]+ty:.3f} L {p2[0]+tx:.3f},{p2[1]+ty:.3f} L {c_x+tx:.3f},{c_y+ty:.3f} Z '
                f'M {p2[0]+tx:.3f},{p2[1]+ty:.3f} L {p3[0]+tx:.3f},{p3[1]+ty:.3f} L {c_x+tx:.3f},{c_y+ty:.3f} Z '
                f'M {p3[0]+tx:.3f},{p3[1]+ty:.3f} L {p1[0]+tx:.3f},{p1[1]+ty:.3f} L {c_x+tx:.3f},{c_y+ty:.3f} Z ')

    paths = ""
    
    # Iterate over a slightly larger grid (-1 to 2) to ensure all boundary 
    # overlapping shapes are drawn seamlessly so the tile can repeat flawlessly.
    for i in range(-1, 3):
        x = (d / 2) * i
        dy = (h / 2) if i % 2 == 1 else 0
        for j in range(-1, 3):
            y = h * j
            
            # Render Cluster 1 (A points) translated to y + dy - l/2
            paths += draw_cluster(x, y + dy - l/2, pts_A, 1)
            
            # Render Cluster 2 (B points) translated to y + dy + l/2
            paths += draw_cluster(x, y + dy + l/2, pts_B, -1)

    # Match the stroke weight proportion
    stroke_width = 2.78

    # Create a 100% unique ID for this specific genetic combination to prevent color clashing
    unique_id = f"asanoha_{bg_color[1:]}_{fg_color[1:]}_{rotation}_{str(scale).replace('.', '_')}"

    # Added rotate({rotation}) to physically spin the pattern canvas
    svg_content = f"""<svg xmlns="http://www.w3.org/2000/svg" width="100%" height="100%">
  <defs>
    <pattern id="{unique_id}" patternUnits="userSpaceOnUse" width="{d}" height="{h}" patternTransform="scale({scale}) rotate({rotation})">
      <rect width="{d}" height="{h}" fill="{bg_color}" />
      <path d="{paths}" fill="none" stroke="{fg_color}" stroke-width="{stroke_width}" stroke-linejoin="miter" stroke-linecap="round" />
    </pattern>
  </defs>
  <rect width="100%" height="100%" fill="url(#{unique_id})" />
</svg>"""
    
    return svg_content

# --- Execution Block ---
if __name__ == "__main__":
    test_svg = generate_asanoha_svg("#ffffff", "#000000", 30, 1.0)
    with open("asanoha.svg", "w", encoding="utf-8") as file:
        file.write(test_svg)
    print("Successfully generated asanoha.svg")