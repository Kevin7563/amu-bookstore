#!/usr/bin/env python3
"""從 ~/workspace/novel-yongye 生成 data.js（章節 + 壓縮插畫 base64）。
更新流程：新增 chNN.md 後重跑本腳本，再把 index.html/data.js/README.md push 到 GitHub，Pages 自動部署。"""
import base64, glob, io, json, os, re
from PIL import Image

SRC = os.path.expanduser("~/workspace/novel-yongye")
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data.js")

def img_data_uri(path, max_w=1000, quality=72):
    if not os.path.exists(path):
        return None
    im = Image.open(path).convert("RGB")
    if im.width > max_w:
        im = im.resize((max_w, int(im.height * max_w / im.width)), Image.LANCZOS)
    buf = io.BytesIO()
    im.save(buf, "WEBP", quality=quality)
    return "data:image/webp;base64," + base64.b64encode(buf.getvalue()).decode()

chapters = []
for path in sorted(glob.glob(os.path.join(SRC, "chapters", "ch*.md"))):
    m = re.search(r"ch(\d+)\.md$", path)
    if not m:
        continue
    num = int(m.group(1))
    text = open(path, encoding="utf-8").read().strip()
    lines = text.split("\n")
    title = lines[0].lstrip("# ").strip() if lines and lines[0].startswith("#") else f"第{num}章"
    body = "\n".join(lines[1:]).strip()
    paras = [p.strip() for p in re.split(r"\n\s*\n", body) if p.strip()]
    words = len(re.sub(r"\s", "", body))
    illus = None
    for cand in glob.glob(os.path.join(SRC, "illustrations", f"ch{num:02d}-*.webp")):
        illus = img_data_uri(cand)
        break
    chapters.append({"n": num, "title": title, "paras": paras, "words": words, "illus": illus})

chapters.sort(key=lambda c: c["n"])
data = {
    "title": "霧海唯一玩家",
    "author": "阿姆",
    "genre": ["異世界", "系統流", "經營升級"],
    "synopsis": "現代系統工程師沈霧一覺醒來，成了霧海大陸拍賣台上的奴隸，被一支窮到住馬廄、吃泡麵的冒險者小隊買下。這個世界的人靠「星紋」覺醒元素之力，唯獨他沒有星紋，卻擁有全世界唯一的玩家系統：面板、任務、背包、合成、淨化，還有獨一無二的「霧」系元素。\n\n本體脆弱、身分是逃奴、小隊還欠著一屁股債——沈霧只能靠算帳、接任務、淨化素材一步步翻身。從小隊帳房到公會新星，從商會合夥人到霧港城主，當永霧深處的古神開始低語，他必須弄清楚：這個系統，到底是誰給他的？",
    "cover": img_data_uri(os.path.join(SRC, "illustrations", "cover-gate.webp"), max_w=800),
    "chapters": chapters,
    "totalWords": sum(c["words"] for c in chapters),
}
with open(OUT, "w", encoding="utf-8") as f:
    f.write("window.BOOK_DATA=")
    json.dump(data, f, ensure_ascii=False)
    f.write(";\n")
print(f"chapters={len(chapters)} totalWords={data['totalWords']} data.js={os.path.getsize(OUT)//1024}KB")
