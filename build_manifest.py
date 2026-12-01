#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
build_manifest.py —— 由 data/reports.json 生成浏览器可直接加载的 assets/reports.js

为什么要多这一步：
  站点要支持「双击 index.html 本地打开」。浏览器在 file:// 协议下会拦截
  fetch('data/reports.json')，所以清单必须写成 <script> 能加载的 JS 文件。

用法：
  python3 build_manifest.py            # 生成 assets/reports.js
  python3 build_manifest.py --scan     # 顺便扫描 reports/ 目录，报告漏登记的文件

新增一篇报告的标准流程：
  1. 把 HTML 放进 reports/
  2. 在 data/reports.json 的 reports 数组里加一条（id / title / summary / date / tags / file）
  3. 运行 python3 build_manifest.py
"""

import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(ROOT, "data", "reports.json")
OUT = os.path.join(ROOT, "assets", "reports.js")
REPORTS_DIR = os.path.join(ROOT, "reports")


def load():
    with open(DATA, encoding="utf-8") as f:
        return json.load(f)


def title_of(path):
    """从 HTML 里取 <title>，作为未登记文件的兜底标题。"""
    try:
        with open(path, encoding="utf-8", errors="ignore") as f:
            head = f.read(6000)
    except OSError:
        return None
    m = re.search(r"<title[^>]*>(.*?)</title>", head, re.S | re.I)
    return re.sub(r"\s+", " ", m.group(1)).strip() if m else None


def scan(data):
    """列出 reports/ 下存在但没登记的 HTML，以及登记了却找不到文件的条目。"""
    registered = {r.get("file", "") for r in data.get("reports", [])}
    on_disk = set()
    if os.path.isdir(REPORTS_DIR):
        for name in sorted(os.listdir(REPORTS_DIR)):
            if name.lower().endswith((".html", ".htm")):
                on_disk.add("reports/" + name)

    missing = sorted(f for f in registered if f and not os.path.exists(os.path.join(ROOT, f)))
    orphans = sorted(on_disk - registered)

    if missing:
        print("[!] 清单里有条目但文件不存在：")
        for f in missing:
            print("    -", f)
    if orphans:
        print("[!] reports/ 下有文件但没登记（首页不会显示）：")
        for f in orphans:
            t = title_of(os.path.join(ROOT, f))
            print("    -", f, "|", t or "(无 title)")
        print("    → 在 data/reports.json 里补一条，或参考 README 的字段说明。")
    if not missing and not orphans:
        print("[✓] 清单与 reports/ 目录一致。")
    return not missing and not orphans


def build(data):
    reports = data.get("reports", [])
    # 按日期倒序，同日期按标题
    reports = sorted(reports, key=lambda r: (r.get("date", ""), r.get("title", "")), reverse=True)

    payload = {
        "site": data.get("site", {}),
        "reports": [
            {
                "id": r.get("id") or os.path.splitext(os.path.basename(r.get("file", "")))[0],
                "title": r.get("title", "未命名报告"),
                "subtitle": r.get("subtitle", ""),
                "summary": r.get("summary", ""),
                "date": r.get("date", ""),
                "tags": r.get("tags", []),
                "file": r.get("file", ""),
                "badge": r.get("badge", ""),
                "featured": bool(r.get("featured", False)),
            }
            for r in reports
        ],
    }

    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    body = json.dumps(payload, ensure_ascii=False, indent=2)
    with open(OUT, "w", encoding="utf-8") as f:
        f.write("/* 自动生成，请勿手改。改 data/reports.json 后运行 build_manifest.py */\n")
        f.write("window.SITE_DATA = ")
        f.write(body)
        f.write(";\n")
    print("[✓] 已生成 assets/reports.js，共 %d 篇报告。" % len(payload["reports"]))


if __name__ == "__main__":
    data = load()
    build(data)
    if "--scan" in sys.argv:
        scan(data)
