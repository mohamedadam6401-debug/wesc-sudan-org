import pathlib
from PIL import Image
base = pathlib.Path("/home/claude/wesc-app/public/assets/img")
made = {"sm": 0, "xs": 0}
for variant, width, q in (("sm", 560, 72), ("xs", 140, 70)):
    for sub in ("gallery", "people"):
        src_dir = base / sub
        if not src_dir.exists():
            continue
        out_dir = base / variant / sub
        out_dir.mkdir(parents=True, exist_ok=True)
        for f in sorted(src_dir.glob("*.jpg")):
            dst = out_dir / f.name
            im = Image.open(f)
            w, h = im.size
            if w <= width and dst.exists():
                continue
            sc = min(1.0, width / w)
            im = im.convert("RGB").resize((round(w * sc), round(h * sc)), Image.LANCZOS)
            im.save(dst, "JPEG", quality=q, optimize=True, progressive=True)
            made[variant] += 1
for v in made:
    d = base / v
    tot = sum(f.stat().st_size for f in d.rglob("*.jpg"))
    print(f"{v}: {made[v]} files, {tot/1048576:.1f} MB")
