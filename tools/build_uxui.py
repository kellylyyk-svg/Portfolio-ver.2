"""index.html(웹·콘텐츠용)로 uxui/index.html(UX/UI용)을 만듭니다.
index.html을 고친 뒤 저장소 폴더에서 실행: python3 tools/build_uxui.py
"""
import os, re

ORDER = ["app", "web", "game", "graphics"]

with open("index.html", encoding="utf-8", newline="") as f:
    s = f.read()

blocks = {n: re.search(rf"[ \t]*<!-- BLOCK:{n} -->.*?<!-- /BLOCK:{n} -->", s, re.S).group(0) for n in ORDER}
start = min(s.index(b) for b in blocks.values())
end = max(s.index(b) + len(b) for b in blocks.values())
s = s[:start] + "\n\n".join(blocks[n] for n in ORDER) + s[end:]

nav_start, nav_end = s.index("<!-- NAV:"), s.index("<!-- /NAV -->")
parts = re.split(r"(?=<!-- NAV:)", s[nav_start:nav_end])
nav = {re.match(r"<!-- NAV:(\w+)", p).group(1): p for p in parts if p.strip()}
s = s[:nav_start] + "".join(nav[n] for n in ORDER) + s[nav_end:]

s = s.replace('"./images/', '"../images/').replace('href="css/', 'href="../css/').replace('src="script/', 'src="../script/')
s = s.replace("웹·콘텐츠 디자이너 포트폴리오", "UX/UI 디자이너 포트폴리오")
s = s.replace('content="https://kellylyyk-svg.github.io/Portfolio-ver.2/">', 'content="https://kellylyyk-svg.github.io/Portfolio-ver.2/uxui/">')

os.makedirs("uxui", exist_ok=True)
with open("uxui/index.html", "w", encoding="utf-8", newline="") as f:
    f.write(s)
