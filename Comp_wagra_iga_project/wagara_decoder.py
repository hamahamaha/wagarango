# wagara_decoder.py
# The core engine that translates 19-bit binary genes into Wagara SVG patterns.

from patterns import ajiro, amime, asanoha, chidori, higaki, hishi, ichimatsu, kagasuri, kagome, kakutsunagi, kaminari, kikkou, kuginuki, manji, nejiume, sayagata, seigaiha, shippo, uroko, yagasuri

# --- 1. COLOR PALETTE (Expanded to exactly 32 colors) ---
# This eliminates bias because 5 bits (2^5) equals exactly 32 combinations.
# --- 1. COLOR PALETTE (Expanded to exactly 32 colors) ---
COLORS = [
    # 0-9: Vivid (v)
    "#E60012", "#F39800", "#FFF100", "#8FC31F", "#009944",
    "#00A597", "#0068B7", "#333399", "#920783", "#E4007F",

    # 10-19: Light (lt)
    "#FFB3B3", "#FFD1A3", "#FFFFB3", "#D9F2A3", "#A3E6B8",
    "#A3E6E0", "#B3D4FF", "#BDBDE6", "#E6B3DB", "#FFB3D9",

    # 20-29: Dark (dk)
    "#800000", "#994C00", "#998A00", "#4C6611", "#004D22",
    "#00534C", "#00345C", "#1A1A4D", "#4A0442", "#730040",

    # 30-31: White and Black
    "#FFFFFF", "#000000"
]

# --- 2. PATTERN FUNCTIONS ---
PATTERNS = [
    ajiro.generate_ajiro_svg,
    amime.generate_amime_svg,
    asanoha.generate_asanoha_svg,
    chidori.generate_chidori_svg,
    higaki.generate_higaki_svg,
    hishi.generate_hishi_svg,
    ichimatsu.generate_ichimatsu_svg,
    kagasuri.generate_kagasuri_svg,
    kagome.generate_kagome_svg,
    kakutsunagi.generate_kakutsunagi_svg,
    kaminari.generate_kaminari_svg,
    kikkou.generate_kikkou_svg,
    kuginuki.generate_kuginuki_svg,
    manji.generate_manji_svg,
    nejiume.generate_nejiume_svg,
    sayagata.generate_sayagata_svg,
    seigaiha.generate_seigaiha_svg,
    shippo.generate_shippo_svg,
    uroko.generate_uroko_svg,
    yagasuri.generate_yagasuri_svg
]

# --- 3. PARAMETERS ---
ROTATIONS = [0, 30, 60, 90]
SCALES = [0.8,1.0, 1.5, 2.0]

# --- 4. DECODER FUNCTION ---
def decode_and_generate_svg(binary_gene: str) -> str:
    """
    Decodes 19-bit binary into visual parameters and returns the SVG string.
    Rule: Foreground and Background colors can NEVER be the same.
    """
    if len(binary_gene) != 19:
        raise ValueError("Gene must be 19 bits.")

    # Slice binary gene
    bg_idx = int(binary_gene[0:5], 2)         # Bits 0-4 (5 bits)
    fg_idx = int(binary_gene[5:10], 2)        # Bits 5-9 (5 bits)
    pt_idx = int(binary_gene[10:15], 2)       # Bits 10-14 (5 bits)
    rt_idx = int(binary_gene[15:17], 2)       # Bits 15-16 (2 bits)
    sc_idx = int(binary_gene[17:19], 2)       # Bits 17-18 (2 bits)

    # Assign Initial Colors
    bg_color = COLORS[bg_idx % len(COLORS)]
    fg_color = COLORS[fg_idx % len(COLORS)]

    # --- STRICT COLOR VARIETY RULE ---
    # If the randomly selected colors match, shift the foreground index
    # until a different color is found.
    temp_fg_idx = fg_idx
    while bg_color == fg_color:
        temp_fg_idx += 1
        fg_color = COLORS[temp_fg_idx % len(COLORS)]

    # Assign Pattern, Rotation, and Scale
    pattern_func = PATTERNS[pt_idx % len(PATTERNS)]
    rotation = ROTATIONS[rt_idx % len(ROTATIONS)]
    scale = SCALES[sc_idx % len(SCALES)]

    # Debugging print (Check your terminal while the app is running)
    print(f"[Decoder] {pattern_func.__module__} | BG: {bg_color} | FG: {fg_color}")

    # Call the generator from the pattern file
    return pattern_func(bg_color, fg_color, rotation, scale)

# Optional: Test block
if __name__ == "__main__":
    test_gene = "0000000000000000000" # All zero (Red on Red conflict test)
    print("Testing Decoder with conflict gene...")
    svg = decode_and_generate_svg(test_gene)
    with open("test_wagara.svg", "w") as f:
        f.write(svg)
    print("Generated test_wagara.svg (Check for visibility!)")