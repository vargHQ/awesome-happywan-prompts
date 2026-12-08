#!/usr/bin/env python3
"""Builds README.md, prompts.json, llms.txt and the GitHub Pages site (docs/) from the data below.

    python3 build.py           write every file
    python3 build.py --check   exit 1 if a generated file is out of date

One source for every page (items.json plus the text below), so the README, the site and the JSON never disagree.
"""
import html
import json
import sys
from pathlib import Path

ROOT = Path(__file__).parent
REPO = "vargHQ/awesome-happywan-prompts"
SITE = "https://varghq.github.io/awesome-happywan-prompts/"
S3 = "https://s3.varg.ai/files/194b94d0-58ff-4e8b-91de-4f1959d04013/"
HOWTO = "https://varg.ai/how-to/"
UPDATED = "2026-12-08"

FACTS = [
    ("Model", "HappyWan by Alibaba, released 2026-12-07 (tested before launch as \"Black Falcon\"), in two tiers: HappyWan and HappyWan Prime"),
    ("Length", "2 to 45 seconds in one generation, with dialogue, music and sound effects made in the same pass"),
    ("Price on varg (480p / 720p / 1080p)", "HappyWan $0.05 / $0.10 / $0.20 a second, Prime $0.068 / $0.14 / $0.28; a 45-second clip at 720p is $4.50 or $6.30"),
    ("Speed on varg, request to file", "10 s at 720p: 119 s on Prime, 390 s on standard; 45 s on Prime: 10-12 min (launch week)"),
    ("What you attach picks the mode", "text; one or two images (first and last frame); 3+ images or audio = up to 50 reference images and 10 audio clips; a video = an edit"),
    ("Prompt length", "up to 25,000 characters on varg, enough for a second-by-second beat sheet"),
    ("Known issues", "two of our three reference-image clips repeated about 25% of their frames; violence is softened; extend and reference videos are not on varg yet"),
]

# One entry per use case, in items.json. `posts` are the X posts that showed it; `result` is our own run on varg.
ITEMS = json.loads((ROOT / "items.json").read_text())

FAQ = [
    ("What is HappyWan?", "Alibaba's video model, released on 2026-12-07. It makes up to 45 seconds of video with sound in one generation, from text, one or two frames, up to 50 reference images and 10 audio clips, or a video to edit. It ran on Higgsfield's arena as \"Black Falcon\" before launch and was #1 there."),
    ("How much does HappyWan cost?", "On varg $0.05, $0.10 or $0.20 a second at 480p, 720p or 1080p; HappyWan Prime $0.068, $0.14 or $0.28. A 10-second clip at 720p is $1.00 or $1.40. That is fal's list price, with no markup. An edit is billed for the source seconds too."),
    ("Is HappyWan better than Seedance 2.5?", "Cheaper ($1.00-1.40 against $2.33 for the same 10 seconds on varg) and it makes 45 seconds at once. Testers on X split on quality: better physics and motion in some tests, weaker character consistency in others."),
    ("HappyWan or HappyWan Prime?", "Prime costs 1.4 times as much and came back about three times faster on varg (119 s against 390 s for 10 seconds at 720p). Use Prime for 45-second clips and while you iterate."),
    ("Why does my HappyWan clip look choppy?", "Some clips repeat frames, the most repeated complaint on X. Our text-to-video clips had none; two of three reference-image clips repeated about a quarter of their frames. Re-run or interpolate."),
    ("Can I use these prompts?", "Yes. Each prompt is credited to the person who posted it, with a link to the post. The images and clips here were made by varg with HappyWan and show made-up people and brands."),
]

RUN = """Every prompt here runs on [varg](https://varg.ai): one key for HappyWan and every other video, image, voice and music model, at the provider's price.

**In Claude, ChatGPT, Cursor or any MCP client:** add the varg MCP server `https://mcp.varg.ai/mcp` (sign in, no key) and paste a prompt with "on HappyWan Prime, 45 seconds". It shows the price before each clip.

**In Claude Code, Codex or Grok:** install the HappyWan skill, then ask in plain words.

```bash
npx skills add vargHQ/skills --skill happy-wan --skill varg-ai
```

**From the API:**

```bash
curl -s -X POST https://api.varg.ai/v2/video \\
  -H "Authorization: Bearer $VARG_API_KEY" -H "Content-Type: application/json" \\
  -d '{"model":"happy_wan_prime","prompt":"…","duration":45,"resolution":"720p","aspect_ratio":"16:9"}'
```

The call returns a job id; poll `GET https://api.varg.ai/v2/jobs/<job_id>`. Attach `files` for image-to-video, references or an edit. A new varg account gets $2.00 free: two 10-second clips on HappyWan."""

LINKS = [
    ("How to use HappyWan: 45-second AI video and prompts", HOWTO + "use-happywan"),
    ("How to make a 45-second AI video in one take", HOWTO + "make-a-45-second-ai-video"),
    ("How to direct AI video actors with reference images", HOWTO + "direct-ai-actors-with-reference-images"),
    ("Best AI video generators in 2026: 6 compared", HOWTO + "best-ai-video-generators"),
    ("HappyWan API on varg (price, call, FAQ)", "https://varg.ai/happywan-api"),
    ("HappyWan vs Seedance 2.5", "https://varg.ai/compare/happy-wan-vs-seedance-2-5"),
    ("The happy-wan agent skill (routes, prompts, recipes)", "https://github.com/vargHQ/skills/blob/main/happy-wan/SKILL.md"),
    ("HappyWan on varg: model spec", "https://varg.ai/models/happy_wan.md"),
]

SOURCES = [
    ("HappyWan launch post, 2026-12-07", "https://x.com/HappyWanAI/status/2129968179116113926"),
    ("Alibaba Cloud launch post", "https://x.com/alibaba_cloud/status/2129975796445970693"),
    ("Higgsfield: #1 on its arena as Black Falcon", "https://x.com/higgsfield/status/2129964158141775933"),
    ("fal endpoints", "https://x.com/fal/status/2129968026179019229"),
    ("fal model page and prices", "https://fal.ai/models/alibaba/happy-wan/text-to-video"),
]

DESCRIPTION = "HappyWan prompts from X, re-run and measured: 45-second AI video, references, edits, prices."
INTRO = (
    "**Awesome HappyWan prompts** is a curated list of the prompts people shared in the first days of Alibaba's "
    "HappyWan (released 2026-12-07), each credited and linked, and re-run by us on HappyWan with its price and time. "
    "The short version: HappyWan makes up to 45 seconds with sound in one generation, from $0.05 a second, with one "
    "cast from up to 50 reference images; Prime is the tier to use for 45-second clips and for iterating."
)


def md_readme():
    out = [f"# Awesome HappyWan prompts", "", f"> {DESCRIPTION}", "",
           f"![Awesome HappyWan prompts: 45-second AI video from one prompt, references and edits, every prompt re-run and measured]({SITE}og.jpg)", "",
           INTRO, "",
           f"Updated {UPDATED} from 142 launch-week posts on X (about 8.3M views). Website: [{SITE}]({SITE}). Guides: [varg how to]({HOWTO}use-happywan).", "",
           "## HappyWan in numbers", "", "| | |", "|---|---|"]
    out += [f"| {k} | {v} |" for k, v in FACTS]
    out += ["", "Measured on varg's production API on 2026-12-07/08, except where a source is named.", "", "## Contents", ""]
    out += [f"- [{it['title']}](#{it['id']})" for it in ITEMS]
    out += ["- [Run these prompts](#run-these-prompts)", "- [Questions](#questions)", "- [Sources](#sources)", ""]
    for it in ITEMS:
        out += [f'<a id="{it["id"]}"></a>', "", f"## {it['title']}", "", f"**{it['q']}** {it['why']}", ""]
        if it["image"]:
            out += [f"![{it['alt']}]({it['image']})", ""]
        out += ["```text", it["prompt"], "```", ""]
        if it["inputs"]:
            out += [f"**Inputs:** {it['inputs']}.", ""]
        if it.get("settings"):
            out += [f"**Settings:** `{it['settings']}`", ""]
        out += [f"**Our run:** {it['result']}" + (f" [Watch it]({it['video']})." if it.get("video") else ""), ""]
        if it["posts"]:
            out += ["**Seen on X:** " + "; ".join(f"[@{a}]({u}) ({n})" for a, u, n in it["posts"]), ""]
        out += ["**Tips:**", ""] + [f"- {t}" for t in it["tips"]] + ["", f"Full guide: {it['guide']}", ""]
    out += ["## Run these prompts", "", RUN, "", "Guides with every step:", ""]
    out += [f"- [{t}]({u})" for t, u in LINKS]
    out += ["", "## Questions", ""]
    for q, a in FAQ:
        out += [f"### {q}", "", a, ""]
    out += ["## Sources", ""] + [f"- [{t}]({u})" for t, u in SOURCES]
    out += ["", "## Add a prompt", "",
            "Open a pull request that adds an entry to `items.json`: a HappyWan prompt you or someone else posted, the link to the post, and what it made. Then run `python3 build.py`. Prompts made on HappyWan only, no real people's faces without their consent, no other brands' logos.", "",
            "## Credits and license", "",
            "Prompts are quoted word for word and belong to their authors, linked next to each one. Every image and clip linked here was made by varg with HappyWan (references with FLUX 3.1) and shows made-up people and brands. Text and code: MIT.", "",
            f"Made by [varg](https://varg.ai): one API, MCP and CLI for AI video, image, voice and music models. Browse more at [varg how to]({HOWTO}).", ""]
    return "\n".join(out)


def prompts_json():
    return json.dumps({"name": "Awesome HappyWan prompts", "updated": UPDATED, "model": "happy_wan", "site": SITE,
                       "items": [{k: it[k] for k in ("id", "title", "q", "prompt", "inputs", "settings", "result", "image", "video", "guide")} | {"posts": [{"author": a, "url": u, "note": n} for a, u, n in it["posts"]]} for it in ITEMS]},
                      indent=2, ensure_ascii=False) + "\n"


def llms():
    out = ["# Awesome HappyWan prompts", "", f"> {DESCRIPTION}", "", INTRO.replace("**", ""), "",
           "## Facts", ""] + [f"- {k}: {v}" for k, v in FACTS] + ["", "## Prompts", ""]
    for it in ITEMS:
        out += [f"- {it['title']}: `{it['prompt'][:160]}{'…' if len(it['prompt']) > 160 else ''}` Result: {it['result']} Guide: {it['guide']}"]
    out += ["", "## Run", "", "- varg MCP: https://mcp.varg.ai/mcp (OAuth, no key); model ids happy_wan, happy_wan_prime",
            "- Agent skill: npx skills add vargHQ/skills --skill happy-wan --skill varg-ai",
            "- Model spec: https://varg.ai/models/happy_wan.md", "", "## Guides", ""] + [f"- [{t}]({u})" for t, u in LINKS]
    out += ["", f"Full list as JSON: https://raw.githubusercontent.com/{REPO}/main/prompts.json", ""]
    return "\n".join(out)


def esc(s):
    return html.escape(s, quote=True)


def site():
    cards = []
    for it in ITEMS:
        img = f'<img src="{esc(it["image"])}" alt="{esc(it["alt"])}" loading="lazy">' if it["image"] else ""
        posts = " · ".join(f'<a href="{esc(u)}">@{esc(a)}</a> <span>{esc(n)}</span>' for a, u, n in it["posts"])
        tips = "".join(f"<li>{esc(t)}</li>" for t in it["tips"])
        cards.append(f'''<article id="{it["id"]}">
<h2>{esc(it["title"])}</h2>
<p class="q"><strong>{esc(it["q"])}</strong> {esc(it["why"])}</p>
{img}
<div class="prompt"><button data-copy>Copy</button><pre>{esc(it["prompt"])}</pre></div>
{f'<p><b>Inputs:</b> {esc(it["inputs"])}.</p>' if it["inputs"] else ''}
{f'<p><b>Settings:</b> <code>{esc(it["settings"])}</code></p>' if it.get("settings") else ''}
<p><b>Our run:</b> {esc(it["result"])}{f' <a href="{esc(it["video"])}">Watch it</a>.' if it.get("video") else ''}</p>
{f'<p class="src"><b>Seen on X:</b> {posts}</p>' if it["posts"] else ''}
<ul>{tips}</ul>
<p><a class="guide" href="{esc(it["guide"])}">Full guide →</a></p>
</article>''')
    facts = "".join(f"<tr><th>{esc(k)}</th><td>{esc(v)}</td></tr>" for k, v in FACTS)
    faq = "".join(f"<h3>{esc(q)}</h3><p>{esc(a)}</p>" for q, a in FAQ)
    links = "".join(f'<li><a href="{esc(u)}">{esc(t)}</a></li>' for t, u in LINKS)
    sources = "".join(f'<li><a href="{esc(u)}">{esc(t)}</a></li>' for t, u in SOURCES)
    ld = [
        {"@context": "https://schema.org", "@type": "WebPage", "name": "Awesome HappyWan prompts", "url": SITE, "description": DESCRIPTION,
         "dateModified": UPDATED, "image": SITE + "og.jpg", "publisher": {"@type": "Organization", "name": "varg", "url": "https://varg.ai"},
         "about": {"@type": "SoftwareApplication", "name": "HappyWan", "applicationCategory": "MultimediaApplication", "creator": {"@type": "Organization", "name": "Alibaba"}}},
        {"@context": "https://schema.org", "@type": "ItemList", "name": "HappyWan prompts, re-run and measured", "itemListElement": [
            {"@type": "ListItem", "position": i + 1, "url": SITE + "#" + it["id"], "name": it["title"]} for i, it in enumerate(ITEMS)]},
        {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ]},
    ]
    ld_html = "\n".join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>' for x in ld)
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Awesome HappyWan prompts: 45-second AI video, tested</title>
<meta name="description" content="{esc(DESCRIPTION)}">
<link rel="canonical" href="{SITE}">
<meta property="og:type" content="website">
<meta property="og:title" content="Awesome HappyWan prompts">
<meta property="og:description" content="{esc(DESCRIPTION)}">
<meta property="og:url" content="{SITE}">
<meta property="og:image" content="{SITE}og.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<link rel="alternate" type="text/plain" href="{SITE}llms.txt" title="llms.txt">
{ld_html}
<style>
:root{{--bg:#070708;--panel:#0e0e0f;--line:rgba(255,255,255,.1);--text:#f2f2f3;--muted:rgba(255,255,255,.62);--accent:#ff5315}}
*{{box-sizing:border-box}}
body{{margin:0;background:var(--bg);color:var(--text);font:16px/1.6 -apple-system,BlinkMacSystemFont,"Segoe UI",Inter,Roboto,sans-serif}}
main{{max-width:880px;margin:0 auto;padding:40px 16px 80px}}
a{{color:var(--accent)}}
.kicker{{font:600 12px/1 ui-monospace,Menlo,monospace;letter-spacing:.16em;text-transform:uppercase;color:var(--accent)}}
h1{{font-size:clamp(34px,7vw,56px);line-height:1.05;letter-spacing:-.03em;margin:12px 0 16px}}
.lead{{font-size:18px;color:var(--muted)}}
table{{width:100%;border-collapse:collapse;margin:24px 0;font-size:14px}}
th,td{{text-align:left;vertical-align:top;padding:10px 12px;border-top:1px solid var(--line)}}
th{{width:34%;color:var(--muted);font-weight:500}}
nav ol{{columns:2;padding-left:20px;color:var(--muted)}}
article{{background:var(--panel);border:1px solid var(--line);border-radius:20px;padding:24px;margin:28px 0}}
article h2{{margin:0 0 8px;font-size:26px;letter-spacing:-.02em}}
article img{{width:100%;border-radius:12px;margin:12px 0;display:block}}
.q{{color:var(--muted)}} .q strong{{color:var(--text)}}
.prompt{{position:relative;background:#000;border:1px solid var(--line);border-radius:12px;margin:12px 0}}
.prompt pre{{margin:0;padding:16px 16px 16px;white-space:pre-wrap;word-break:break-word;font:13px/1.55 ui-monospace,Menlo,monospace}}
.prompt button{{position:absolute;top:8px;right:8px;background:var(--accent);color:#fff;border:0;border-radius:8px;padding:6px 10px;font:600 12px sans-serif;cursor:pointer}}
.src span{{color:var(--muted)}}
.guide{{font-weight:600}}
section{{margin-top:48px}}
footer{{margin-top:56px;color:var(--muted);font-size:14px}}
@media (max-width:600px){{nav ol{{columns:1}} th{{width:40%}}}}
</style>
</head>
<body>
<main>
<div class="kicker">HappyWan · updated {UPDATED}</div>
<h1>Awesome HappyWan prompts</h1>
<p class="lead">{esc(INTRO.replace("**", ""))}</p>
<p>From 142 launch-week posts on X. Source and JSON on <a href="https://github.com/{REPO}">GitHub</a>; step-by-step guides on <a href="{HOWTO}use-happywan">varg how to</a>.</p>
<table>{facts}</table>
<nav><ol>{"".join(f'<li><a href="#{it["id"]}">{esc(it["title"])}</a></li>' for it in ITEMS)}</ol></nav>
{"".join(cards)}
<section id="run"><h2>Run these prompts</h2>
<p>Every prompt runs on <a href="https://varg.ai">varg</a>: one key for HappyWan and every other video, image, voice and music model, at the provider's price. Add the varg MCP server <code>https://mcp.varg.ai/mcp</code> to Claude, ChatGPT or Cursor (sign in, no key), or install the agent skill: <code>npx skills add vargHQ/skills --skill happy-wan --skill varg-ai</code>. A new account gets $2.00 free: two 10-second HappyWan clips.</p>
<ul>{links}</ul></section>
<section id="questions"><h2>Questions</h2>{faq}</section>
<section id="sources"><h2>Sources</h2><ul>{sources}</ul></section>
<footer>Prompts are quoted word for word and belong to their authors, linked next to each one. Every image and clip here was made by varg with HappyWan and shows made-up people and brands. Made by <a href="https://varg.ai">varg</a>.</footer>
</main>
<script>
document.querySelectorAll("[data-copy]").forEach(function(b){{b.addEventListener("click",function(){{var t=b.parentNode.querySelector("pre").textContent;try{{navigator.clipboard.writeText(t);b.textContent="Copied";setTimeout(function(){{b.textContent="Copy"}},1500)}}catch(e){{}}}})}});
</script>
</body>
</html>
'''


def sitemap():
    return f'''<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
  <url><loc>{SITE}</loc><lastmod>{UPDATED}</lastmod></url>
  <url><loc>{SITE}llms.txt</loc><lastmod>{UPDATED}</lastmod></url>
</urlset>
'''


FILES = {
    "README.md": md_readme,
    "prompts.json": prompts_json,
    "llms.txt": llms,
    "docs/index.html": site,
    "docs/llms.txt": llms,
    "docs/sitemap.xml": sitemap,
    "docs/robots.txt": lambda: f"User-agent: *\nAllow: /\nSitemap: {SITE}sitemap.xml\n",
}

if __name__ == "__main__":
    check = "--check" in sys.argv
    stale = []
    for name, fn in FILES.items():
        p = ROOT / name
        text = fn()
        if check:
            if not p.exists() or p.read_text() != text:
                stale.append(name)
        else:
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_text(text)
    if check and stale:
        sys.exit("out of date: " + ", ".join(stale) + " (run python3 build.py)")
    print("ok" if check else f"wrote {len(FILES)} files")
