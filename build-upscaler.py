#!/usr/bin/env python3
"""ห่อ upscaler.html (ฟอร์แมต Artifact ที่ไม่มี head) ให้เป็นหน้าเว็บเต็มรูปแบบสำหรับ GitHub Pages"""
import re, pathlib, sys

SRC = pathlib.Path(__file__).parent / "upscaler.html"
OUT = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else pathlib.Path(__file__).parent / "upscale" / "index.html"

body = SRC.read_text(encoding="utf-8")

# charset กับ title ย้ายขึ้นไปอยู่ใน <head> ที่สร้างให้
body = re.sub(r"\s*<meta charset=[^>]*>\s*", "", body, count=1, flags=re.I)
m = re.match(r"\s*<title>(.*?)</title>\s*", body, re.S)
title = m.group(1).strip() if m else "Boyudon Upscaler"
if m:
    body = body[m.end():]

DESC = ("ขยายภาพให้ความละเอียดสูงขึ้นในเบราว์เซอร์ เลือกได้ระหว่าง Lanczos ที่ทำงานทันทีแบบออฟไลน์ "
        "กับโมเดล AI Swin2SR ที่รันบน WebGPU ตั้งเป้าเป็นเมกะพิกเซลได้ตรง ๆ เช่น 4 MP ขั้นต่ำของ Adobe Stock "
        "ภาพไม่ถูกอัปโหลดไปไหน")
ICON = ("data:image/svg+xml,<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 100 100'>"
        "<text y='.9em' font-size='90'>%F0%9F%94%8D</text></svg>")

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
