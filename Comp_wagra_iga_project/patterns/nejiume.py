import math

def generate_nejiume_svg(bg_color, fg_color, rotation, scale):
    """
    Generates a beautifully spaced, seamless Nejiume (Twisted Plum Blossom) pattern.
    Uses a 120x120 tile with perfectly staggered (Chidori) positioning to eliminate clipping and overlapping.
    """
    line_thickness = 3

    # タイルサイズを適切に設定（広すぎず狭すぎない絶妙な余白）
    tile_size = 120

    # 花のサイズ設定（隣と重ならないように調整）
    r_center = 18.0
    r_petal = 15.0

    # ★互い違い（千鳥）配置のための座標リスト
    # 端っこで切れないように四隅に配置し、さらにド真ん中に1つ配置することで
    # 理想的なシームレス和柄になります。
    centers = [
        (0, 0),                         # 左上
        (tile_size, 0),                 # 右上
        (0, tile_size),                 # 左下
        (tile_size, tile_size),         # 右下
        (tile_size / 2, tile_size / 2)  # 中央（互い違いになる部分）
    ]

    circles_svg = ""
    arcs_svg = ""

    for cx_tile, cy_tile in centers:
        for i in range(5):
            # 5枚の花びらの角度計算
            angle = (2 * math.pi / 5) * i - (math.pi / 10)

            cx = cx_tile + r_center * math.cos(angle)
            cy = cy_tile + r_center * math.sin(angle)

            # 1. 塗りつぶしの円（花びら）
            circles_svg += f'        <circle cx="{cx:.3f}" cy="{cy:.3f}" r="{r_petal:.3f}" fill="{fg_color}" />\n'

            # 2. ねじりを表現するフチ線
            start_angle = angle + math.pi
            end_angle = angle + 2 * math.pi

            sx = cx + r_petal * math.cos(start_angle)
            sy = cy + r_petal * math.sin(start_angle)
            ex = cx + r_petal * math.cos(end_angle)
            ey = cy + r_petal * math.sin(end_angle)

            arcs_svg += f'        <path d="M {sx:.3f},{sy:.3f} A {r_petal:.3f},{r_petal:.3f} 0 0,1 {ex:.3f},{ey:.3f}" fill="none" stroke="{bg_color}" stroke-width="{line_thickness}" stroke-linecap="round" />\n'

    # ユニークIDの生成
    unique_id = f"nejiume_{bg_color[1:]}_{fg_color[1:]}_{rotation}_{str(scale).replace('.', '_')}"

    # SVGの組み立て
    svg_content = f"""<svg xmlns="http://www.w3.org/2000/svg" width="100%" height="100%">
  <defs>
    <pattern id="{unique_id}" patternUnits="userSpaceOnUse" width="{tile_size}" height="{tile_size}" patternTransform="scale({scale}) rotate({rotation})">
      <rect width="{tile_size}" height="{tile_size}" fill="{bg_color}" />

      <g>
{circles_svg}{arcs_svg}      </g>
    </pattern>
  </defs>

  <rect width="100%" height="100%" fill="url(#{unique_id})" />
</svg>"""

    return svg_content

# --- Execution Block ---
if __name__ == "__main__":
    test_svg = generate_nejiume_svg(
        bg_color="#161a1d",
        fg_color="#a4161a",
        rotation=30,
        scale=1.5
    )

    filename = "nejiume.svg"
    with open(filename, "w", encoding="utf-8") as file:
        file.write(test_svg)
    print(f"Successfully generated {filename}! Open it in any web browser to view.")