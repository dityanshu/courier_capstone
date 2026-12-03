"""make_screenshots.py - renders program output as terminal-style PNG evidence."""
import re
from PIL import Image, ImageDraw, ImageFont

FONT = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf", 16)
BG, FG, GREEN, TITLE_BG = (30, 30, 36), (220, 220, 220), (120, 220, 120), (55, 55, 66)


def render(lines, path, command):
    cw = FONT.getlength("M")
    lh = 22
    width = int(max(len(l) for l in lines + [command]) * cw) + 60
    height = (len(lines) + 2) * lh + 70
    img = Image.new("RGB", (width, height), BG)
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, width, 34], fill=TITLE_BG)
    for i, c in enumerate([(255, 95, 86), (255, 189, 46), (39, 201, 63)]):
        d.ellipse([14 + i * 22, 11, 26 + i * 22, 23], fill=c)
    d.text((width // 2 - 80, 8), "Terminal - courier_capstone", font=FONT, fill=(200, 200, 200))
    y = 48
    d.text((20, y), "$ " + command, font=FONT, fill=GREEN)
    y += lh
    for l in lines:
        col = (255, 215, 100) if l.startswith("  PHASE") or l.startswith("  INPUT") else FG
        d.text((20, y), l, font=FONT, fill=col)
        y += lh
    img.save(path)


main_out = open("out_main.txt").read().strip("\n")
sections = re.split(r"\n(?==+\n  (?:INPUT|PHASE))", main_out)
sections = [s.strip("\n").split("\n") for s in sections]
# group: 0 input, 1 sort, 2 knapsack, 3 dijkstra, 4 tsp
render(sections[0] + [""] + sections[1], "screenshots/01_input_and_sorting.png", "python3 main.py   # parcels + merge sort")
render(sections[2], "screenshots/02_knapsack_dp.png", "python3 main.py   # knapsack DP")
render(sections[3], "screenshots/03_dijkstra.png", "python3 main.py   # Dijkstra")
render(sections[4], "screenshots/04_tsp_route.png", "python3 main.py   # nearest-neighbour route")
render(open("out_bench.txt").read().strip("\n").split("\n"), "screenshots/05_performance_test.png", "python3 benchmark.py")
