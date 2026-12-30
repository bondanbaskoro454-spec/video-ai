import os, math
from PIL import Image, ImageDraw

os.makedirs("frame", exist_ok=True)
W, H = 540, 960

for i in range(75):
    img = Image.new("RGB", (W, H), (135, 206, 235))
    d = ImageDraw.Draw(img)
    t = i / 75 * math.pi * 4
    bob = int(math.sin(t * 2) * 6)

    d.rectangle([0, 700, W, H], fill=(90, 160, 80))
    d.rectangle([40, 300, 500, 700], fill=(255, 240, 200))
    d.polygon([(20, 300), (270, 180), (520, 300)], fill=(200, 60, 40))
    d.rectangle([40, 560, 500, 700], fill=(160, 100, 50))
    d.text((190, 320), "WARUNG", fill=(0, 0, 0))

    x, y = 270, 470 + bob
    d.rectangle([x-60, y, x+60, y+140], fill=(50, 100, 220))
    d.rectangle([x-50, y-110, x+50, y], fill=(255, 205, 150))
    d.ellipse([x-30, y-75, x-10, y-55], fill=(0, 0, 0))
    d.ellipse([x+10, y-75, x+30, y-55], fill=(0, 0, 0))
    d.arc([x-25, y-55, x+25, y-15], 0, 180, fill=(0, 0, 0), width=4)

    d.line([x-60, y+30, x-120, y+90], fill=(255, 205, 150), width=22)
    wave = math.sin(t * 3) * 0.6
    hx = x + 60 + int(math.cos(-1.2 + wave) * 110)
    hy = y + 30 + int(math.sin(-1.2 + wave) * 110)
    d.line([x+60, y+30, hx, hy], fill=(255, 205, 150), width=22)
    d.ellipse([hx-18, hy-18, hx+18, hy+18], fill=(255, 205, 150))

    img.save(f"frame/{i:03d}.png")

print("done")