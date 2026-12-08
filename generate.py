"""Rebuild README.md from the PickOpenSource catalog (https://pickopensource.com/llms-full.txt)."""
import collections, re, urllib.request

t = urllib.request.urlopen(urllib.request.Request("https://pickopensource.com/llms-full.txt", headers={"User-Agent": "Mozilla/5.0 (compatible; open-source-alternatives generator)"})).read().decode()
sec = t.split("## Projects", 1)[1].split("\n## ", 1)[0]
rx = re.compile(r"^- \[(.+?)\]\((https://pickopensource\.com/project/[^)]+)\): (.*?) License (.+?)\. Hosting (.+?)\. Language (.+?)\. ([\d.,]+k?) GitHub stars\. Last commit (\d{4}-\d\d-\d\d)\.(?: Alternative to (.+?)\.)?$", re.M)
alt = collections.defaultdict(list)
for m in rx.finditer(sec):
    name, url, desc, lic, host, lang, stars, last, alts = m.groups()
    for a in [x.strip() for x in (alts or "").split(",") if x.strip()]:
        alt[a].append((name, url, desc.strip().replace("—", ","), lic, host, stars))
slug = lambda s: re.sub(r"[^a-z0-9 -]", "", s.lower()).replace(" ", "-")
keys = sorted(alt, key=str.lower)
out = ["# Open-source alternatives", "",
       "A list of open-source alternatives to popular paid software, grouped by the product they replace. Each entry shows the license, how it is hosted and its GitHub stars, and links to a page on [PickOpenSource](https://pickopensource.com) with the full comparison: job fit, license terms, self-hosting and repository activity.", "",
       "The list is generated from the PickOpenSource catalog, where every listing is reviewed. Star counts are a snapshot; follow the link for current figures.", "",
       "## Contents", ""] + [f"- [{k}](#{slug(k)})" for k in keys] + [""]
for k in keys:
    out += [f"## {k}", ""] + [f"- [{n}]({u}) - {d} `{l}` `{h}` {s} stars" for n, u, d, l, h, s in sorted(alt[k], key=lambda r: r[0].lower())] + [""]
out += ["## Contributing", "", "Suggest a project at [pickopensource.com/submit](https://pickopensource.com/submit). Listings are reviewed before they appear, and this list is regenerated from the catalog with `python3 generate.py`.", "",
        "## License", "", "[CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/): the list itself is in the public domain.", ""]
open("README.md", "w").write("\n".join(out))
