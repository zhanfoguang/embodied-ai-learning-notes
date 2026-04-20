from pathlib import Path
import math


GRID_SIZE = 16
OBJECT_CENTER = (9, 7)
OBJECT_RADIUS = 3.2


def distance(a, b):
    return math.sqrt((a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2)


def build_maps():
    depth_rows = []
    attention_rows = []

    for y in range(GRID_SIZE):
        depth_row = []
        attention_row = []
        for x in range(GRID_SIZE):
            d = distance((x, y), OBJECT_CENTER)

            # Smaller means closer. The object area is closer to the camera.
            depth = 8.0 + 0.18 * y
            if d <= OBJECT_RADIUS:
                depth = 3.0 + 0.25 * d

            # Grasp attention is high near the object center, low elsewhere.
            attention = max(0.0, 1.0 - d / OBJECT_RADIUS) if d <= OBJECT_RADIUS else 0.0

            depth_row.append(round(depth, 3))
            attention_row.append(round(attention, 3))
        depth_rows.append(depth_row)
        attention_rows.append(attention_row)

    return depth_rows, attention_rows


def write_csv(path, rows):
    lines = [",".join(str(v) for v in row) for row in rows]
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def color_for_attention(value):
    # White -> yellow -> red.
    red = 255
    green = int(255 * (1.0 - value * 0.65))
    blue = int(255 * (1.0 - value))
    return f"rgb({red},{green},{blue})"


def write_attention_svg(path, attention_rows):
    cell = 28
    width = GRID_SIZE * cell
    height = GRID_SIZE * cell
    parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}">',
        '<rect width="100%" height="100%" fill="white"/>',
    ]

    for y, row in enumerate(attention_rows):
        for x, value in enumerate(row):
            fill = color_for_attention(value)
            parts.append(
                f'<rect x="{x * cell}" y="{y * cell}" width="{cell}" height="{cell}" '
                f'fill="{fill}" stroke="#ddd" stroke-width="1"/>'
            )
            if value > 0.65:
                parts.append(
                    f'<circle cx="{x * cell + cell / 2}" cy="{y * cell + cell / 2}" '
                    f'r="{cell * 0.18}" fill="#222"/>'
                )

    parts.append(
        f'<text x="8" y="{height - 8}" font-family="Arial" font-size="14" fill="#333">'
        'Toy grasp attention heatmap: redder cells are better grasp candidates.</text>'
    )
    parts.append("</svg>")
    path.write_text("\n".join(parts), encoding="utf-8")


def main():
    output_dir = Path(__file__).resolve().parents[1] / "outputs_task02"
    output_dir.mkdir(exist_ok=True)

    depth_rows, attention_rows = build_maps()

    depth_path = output_dir / "depth_map.csv"
    attention_csv_path = output_dir / "grasp_attention.csv"
    attention_svg_path = output_dir / "grasp_attention.svg"

    write_csv(depth_path, depth_rows)
    write_csv(attention_csv_path, attention_rows)
    write_attention_svg(attention_svg_path, attention_rows)

    print("Task02 toy perception demo finished.")
    print(f"Depth map: {depth_path}")
    print(f"Attention map CSV: {attention_csv_path}")
    print(f"Attention SVG: {attention_svg_path}")
    print("Interpretation: visual perception can provide depth, segmentation-like masks, and action-oriented attention.")


if __name__ == "__main__":
    main()

