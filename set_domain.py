#!/usr/bin/env python3
"""填上线域名，把 index.html 里的分享封面改成绝对地址。
用法: python3 set_domain.py jim.example.com   或   python3 set_domain.py https://jim.example.com
"""
import sys, re, pathlib

if len(sys.argv) != 2:
    print("用法: python3 set_domain.py 你的域名"); sys.exit(1)

d = sys.argv[1].strip()
if not d.startswith("http"):
    d = "https://" + d
d = d.rstrip("/")

p = pathlib.Path(__file__).parent / "index.html"
h = p.read_text(encoding="utf-8")
h = re.sub(r'(<meta property="og:image" content=")[^"]*(")',
           lambda m: m.group(1) + d + "/assets/cover.jpg" + m.group(2), h)
h = re.sub(r'(<meta name="twitter:image" content=")[^"]*(")',
           lambda m: m.group(1) + d + "/assets/cover.jpg" + m.group(2), h)
p.write_text(h, encoding="utf-8")
print("已把分享封面地址改为:", d + "/assets/cover.jpg")
