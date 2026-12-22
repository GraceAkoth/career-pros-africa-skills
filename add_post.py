"""Add or replace one post in blog.json. Usage: python3 -I add_post.py post.json
post.json: {"id","kind":"linkedin","date":"YYYY-MM-DD","title","body"}"""
import json, re, sys
p = json.load(open(sys.argv[1], encoding="utf-8"))
assert set(p) == {"id", "kind", "date", "title", "body"}, "wrong fields"
assert re.fullmatch(r"li-\d{4}-\d\d-\d\d-[0-9a-f]{4}", p["id"]) and p["kind"] == "linkedin"
assert re.fullmatch(r"\d{4}-\d\d-\d\d", p["date"]) and p["title"].strip() and len(p["body"]) > 80
assert "<" not in p["title"] + p["body"] and "#" not in p["body"], "no HTML or hashtags"
b = json.load(open("blog.json", encoding="utf-8"))
n = len(b)
b = [x for x in b if x["id"] != p["id"]] + [p]
b.sort(key=lambda x: x["date"], reverse=True)
assert len(b) >= n, "posts lost"
open("blog.json", "w", encoding="utf-8").write("[\n" + ",\n".join(json.dumps(x, ensure_ascii=False) for x in b) + "\n]\n")
print(n, "->", len(b), "posts")
