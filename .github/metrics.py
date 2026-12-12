"""Render project activity from public GitHub repositories only."""
import json
import os
import re
from collections import Counter
from pathlib import Path
from urllib.parse import quote
from urllib.request import Request, urlopen
from xml.sax.saxutils import escape

USER = "JoshDilipkumarPatel"
COLORS = ["#64ffda", "#b29aff", "#66bdff", "#ffc077"]


def fetch(path):
    req = Request("https://api.github.com/" + path)
    if os.getenv("GH_TOKEN"):
        req.add_header("Authorization", "Bearer " + os.environ["GH_TOKEN"])
    with urlopen(req, timeout=25) as response:
        return json.load(response), response.headers.get("Link", "")


def projects():
    page = 1
    while True:
        repos, links = fetch(f"users/{USER}/repos?type=owner&per_page=100&page={page}")
        for repo in repos:
            if not (repo["private"] or repo["fork"] or repo["name"] == USER):
                yield repo
        if 'rel="next"' not in links:
            return
        page += 1


def commits(name):
    data, links = fetch(f"repos/{USER}/{quote(name)}/commits?author={USER}&per_page=1")
    last = re.search(r'[?&]page=(\d+)>; rel="last"', links)
    return int(last[1]) if last else len(data)


def label(x, y, value, size=21, color="#edf5ff", weight=500):
    return (f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{weight}" '
            f'fill="{color}">{escape(str(value))}</text>')


def render(repos):
    counts = Counter(r["language"] or "Other" for r in repos)
    languages = counts.most_common()
    if len(languages) > 4:
        languages = languages[:3] + [("Remaining", sum(v for _, v in languages[3:]))]
    recent = sorted((r for r in repos if r["size"] and r["pushed_at"]),
                    key=lambda r: r["pushed_at"], reverse=True)[:3]
    parts = ['<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="264" '
             'viewBox="0 0 1000 264" font-family="Arial, sans-serif">',
             '<rect width="1000" height="264" rx="18" fill="#0b1422"/>',
             '<path d="M413 30V234" stroke="#344154"/>',
             label(28, 43, f"{len(repos)} public projects", 26, COLORS[0], 700),
             label(28, 75, "Primary language", 20, "#b6c5d8"),
             label(443, 43, "Latest pushes", 26, COLORS[0], 700),
             label(443, 75, "Repository", 19, "#b6c5d8"),
             label(723, 75, "Date (UTC)", 19, "#b6c5d8"),
             label(870, 75, "My commits", 19, "#b6c5d8")]
    x = 28
    for i, (lang, count) in enumerate(languages):
        width = 344 * count / len(repos)
        y = 151 + i * 29
        parts += [f'<rect x="{x:.1f}" y="97" width="{max(1,width-2):.1f}" height="11" rx="3" fill="{COLORS[i]}"/>',
                  f'<circle cx="35" cy="{y-7}" r="6" fill="{COLORS[i]}"/>',
                  label(54, y, lang), label(340, y, count)]
        x += width
    names = {"Gemma-4-Developer-Agent-Competition-Google": "Gemma 4 Agent",
             "Enterprise-RAG-Intelligence-Challenge": "Enterprise RAG"}
    for i, repo in enumerate(recent):
        name = repo["name"]
        short = names.get(name, name)
        if len(short) > 21:
            short = short[:20] + "…"
        y = 122 + i * 54
        parts += [label(443, y, short), label(723, y, repo["pushed_at"][:10], 19),
                  label(907, y, commits(name), 22, COLORS[0], 700)]
    return "\n".join(parts + ["</svg>"])


if __name__ == "__main__":
    rows = list(projects())
    if not rows:
        raise RuntimeError("No public projects returned")
    Path("assets/projects.svg").write_bytes(render(rows).encode())
