#!/usr/bin/env python3
"""ห่อ video-upscaler.html (ฟอร์แมต Artifact ที่ไม่มี head) ให้เป็นหน้าเว็บเต็มรูปแบบสำหรับ GitHub Pages"""
import re, pathlib, sys

SRC = pathlib.Path(__file__).parent / "video-upscaler.html"
OUT = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else pathlib.Path(__file__).parent / "upscale" / "video" / "index.html"

body = SRC.read_text(encoding="utf-8")

# charset กับ title ย้ายขึ้นไปอยู่ใน <head> ที่สร้างให้
body = re.sub(r"\s*<meta charset=[^>]*>\s*", "", body, count=1, flags=re.I)
m = re.match(r"\s*<title>(.*?)</title>\s*", body, re.S)
title = m.group(1).strip() if m else "Boyudon Video Upscaler"
if m:
    body = body[m.end():]

DESC = ("ขยายวิดีโอเป็น 4K ในเบราว์เซอร์ ถอดทีละเฟรม ขยายด้วย Lanczos3 บนการ์ดจอ เพิ่มความคมแบบ CAS "
        "แล้วเข้ารหัสใหม่เป็น H.264/HEVC (MP4) หรือ VP9/AV1 (WebM) พร้อมเสียงเดิม "
        "ไฟล์ไม่ถูกอัปโหลดไปไหน ทุกอย่างรันในเครื่องผู้ใช้")
ICON = ("data:image/svg+xml,<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 100 100'>"
        "<text y='.9em' font-size='90'>%F0%9F%8E%9E%EF%B8%8F</text></svg>")

page = f"""<!doctype html>
<html lang="th">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="color-scheme" content="light dark">
<meta name="description" content="{DESC}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{DESC}">
<meta property="og:type" content="website">
<title>{title}</title>
<link rel="icon" href="{ICON}">
<style>*{{margin:0}}</style>
</head>
<body>
{body.strip()}
</body>
</html>
"""

OUT.parent.mkdir(parents=True, exist_ok=True)
OUT.write_text(page, encoding="utf-8")
print(f"{OUT}  ({len(page):,} bytes)")
