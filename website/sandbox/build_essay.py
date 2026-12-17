"""Sandbox build: render an excerpt of a versioned essay (.md with YAML front matter) into essay.html.

This previews the real pipeline: one Markdown source per essay version -> HTML page + downloadable .md
with authorship metadata + SHA-256. Run: python3 build_essay.py
"""
import hashlib, html, re, pathlib

HERE = pathlib.Path(__file__).parent
SRC = HERE / "assets" / "when-scarcity-inverts.v5.md"
raw = SRC.read_text()
sha = hashlib.sha256(raw.encode()).hexdigest()
fm, body = raw.split("\n---\n", 1)

def fm_block(key):
    m = re.search(rf"^{key}: >-\n((?:  .*\n)+)", fm, re.M)
    return " ".join(l.strip() for l in m.group(1).splitlines()) if m else ""

summary = re.findall(r"- label: (.+)\n    text: >-\n((?:      .*\n)+)", fm)
summary = [(k, " ".join(l.strip() for l in v.splitlines())) for k, v in summary]
words = len(re.sub(r"<[^>]+>", " ", body).split())

def inline(t):
    t = html.escape(t, quote=False)
    t = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", r'<a href="\2">\1</a>', t)
    t = re.sub(r"\*([^*]+)\*", r"<em>\1</em>", t)
    t = re.sub(r"\b(IP|LLM|AI|GDPR|EU|US|USA)\b", r'<span class="sc">\1</span>', t)
    t = re.sub(r"\(([A-Z][A-Za-z\-]+(?: et al\.)?(?: &amp; [A-Z][a-z]+)?, \d{4})\)",
               r'<span class="cite">(\1)</span>', t)
    return t

# Take the first two sections only (an excerpt for the wireframe).
sections = re.split(r"^## ", body, flags=re.M)[1:3]
out = []
for si, sec in enumerate(sections):
    title, rest = sec.split("\n", 1)
    out.append(f'<h2 id="s{si+1}"><span class="num">{["I","II","III","IV","V"][si]}.</span> {inline(title)}</h2>')
    blocks = re.split(r"\n\s*\n", rest.strip())
    for b in blocks:
        b = b.strip()
        if b.startswith("<figure"):
            if "wilde" in b:
                cap = re.search(r"<figcaption>(.*?)</figcaption>", b, re.S).group(1)
                out.append(f'<figure class="plate"><img src="assets/wilde-sarony-met-610.jpg" alt="Oscar Wilde, photographed by Napoleon Sarony, 1882."><figcaption>{cap}</figcaption></figure>')
            continue
        if b:
            out.append(f"<p>{inline(b)}</p>")

tmpl = (HERE / "essay.template.html").read_text()
page = (tmpl.replace("{{BODY}}", "\n".join(out))
            .replace("{{SHA}}", sha).replace("{{SHA_SHORT}}", sha[:8] + "…" + sha[-6:])
            .replace("{{WORDS}}", f"{words:,}").replace("{{MIN}}", str(round(words / 230)))
            .replace("{{DEK}}", html.escape(fm_block("dek")))
            .replace("{{SUMMARY}}", "\n".join(f'<div><dt>{html.escape(k)}</dt><dd>{html.escape(v)}</dd></div>' for k, v in summary)))
(HERE / "essay.html").write_text(page)
print("essay.html written;", words, "words; sha256", sha)
