import re
import subprocess
import sys

ROOT = "/Users/chartfumonkey/Documents/Code & Data/breznjak website"

subprocess.run(
    ["./node_modules/.bin/tailwindcss", "-i", "build/input.css", "-o", "css/site.css", "--minify"],
    cwd=ROOT, check=True,
)

css = open(f"{ROOT}/css/site.css", encoding="utf-8").read()
css_inlined = css.replace("../fonts/", "fonts/")

link_pattern = r'<link rel="stylesheet" href="css/site\.css">'
style_pattern = r'<style>/\*! tailwindcss.*?</style>'

for fname in ["index.html", "privacy-policy.html"]:
    path = f"{ROOT}/{fname}"
    html = open(path, encoding="utf-8").read()
    new_block = f"<style>{css_inlined}</style>"
    if re.search(style_pattern, html, flags=re.S):
        html, n = re.subn(style_pattern, lambda m: new_block, html, flags=re.S)
    else:
        html, n = re.subn(link_pattern, lambda m: new_block, html)
    assert n == 1, f"expected 1 replacement in {fname}, got {n}"
    open(path, "w", encoding="utf-8").write(html)
    print(fname, "updated")
