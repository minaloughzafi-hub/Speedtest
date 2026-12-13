"""يولّد icon.png (إذا لم يوجد) ثم أيقونات أندرويد داخل مجلد android/."""
import os, math, shutil
from PIL import Image, ImageDraw

def draw_icon(s=512):
    img = Image.new("RGBA", (s, s), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    d.rounded_rectangle([0, 0, s - 1, s - 1], radius=int(s * .22), fill="#0f172a")
    cx, cy, r, w = s * .5, s * .58, s * .32, int(s * .06)
    box = [cx - r, cy - r, cx + r, cy + r]
    d.arc(box, 180, 360, fill="#334155", width=w)
    d.arc(box, 180, 300, fill="#22d3ee", width=w)
    a = math.radians(300 - 360 + 0)  # زاوية المؤشر
    a = math.radians(-60)
    d.line([(cx, cy), (cx + r * .85 * math.cos(a), cy + r * .85 * math.sin(a))], fill="white", width=int(s * .03))
    d.ellipse([cx - s * .04, cy - s * .04, cx + s * .04, cy + s * .04], fill="white")
    d.rounded_rectangle([cx - r, cy + s * .08, cx + r, cy + s * .1], radius=4, fill="#334155")
    return img

if not os.path.exists("icon.png"):
    draw_icon().save("icon.png")

res = "android/app/src/main/res"
if os.path.isdir(res):
    src = Image.open("icon.png").convert("RGBA")
    for folder, px in {"mdpi": 48, "hdpi": 72, "xhdpi": 96, "xxhdpi": 144, "xxxhdpi": 192}.items():
        out = f"{res}/mipmap-{folder}"
        os.makedirs(out, exist_ok=True)
        ic = src.resize((px, px), Image.LANCZOS)
        for name in ("ic_launcher.png", "ic_launcher_round.png", "ic_launcher_foreground.png"):
            ic.save(f"{out}/{name}")
    shutil.rmtree(f"{res}/mipmap-anydpi-v26", ignore_errors=True)
    print("android icons written")
