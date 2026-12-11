#!/usr/bin/env python3
"""Xuất bài ra văn bản thuần để agent NGƯỜI ĐỌC THỬ đọc (không kèm nguồn, không kèm lập luận của người viết).
  python3 doc_thu.py bai.html > bai-doc-thu.txt"""
import re, sys, html
s = open(sys.argv[1], encoding="utf-8").read()
s = re.sub(r"<(script|style)\b.*?</\1>", "", s, flags=re.S | re.I)
s = re.sub(r"<(h[1-6]|p|li|tr|div|section|blockquote|figcaption|dt|dd|details|summary)\b[^>]*>", "\n", s, flags=re.I)
s = re.sub(r"</t[dh]>", " | ", s, flags=re.I)
s = re.sub(r"<[^>]+>", "", s)
s = html.unescape(s)
s = re.sub(r"[ \t]+", " ", s)
s = re.sub(r"\n\s*\n+", "\n", s)
print(s.strip())
