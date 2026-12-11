import json, re, sys, pathlib

base = pathlib.Path(__file__).parent
deep = {}
cur = None
in_code = False
for name in ("deep1.txt", "deep2.txt", "deep3.txt"):
    for raw in (base / "src" / name).read_text(encoding="utf-8").splitlines():
        if in_code:
            if raw.strip() == "```":
                in_code = False
                cur["c"] = "\n".join(cur["c"])
            else:
                cur["c"].append(raw)
            continue
        line = raw.strip()
        if not line:
            continue
        if line.startswith("@@ "):
            lid = line[3:].strip()
            if lid in deep:
                sys.exit("duplicate " + lid)
            cur = deep[lid] = {"u": [], "c": "", "h": "", "v": [], "f": [], "i": [], "g": []}
            continue
        if line == "```":
            in_code = True
            cur["c"] = []
            continue
        key, _, val = line.partition(": ")
        val = val.strip()
        if key == "U":
            cur["u"].append(val)
        elif key == "H":
            cur["h"] = val
        elif key == "V":
            cur["v"].append(val)
        elif key == "I":
            cur["i"].append(val)
        elif key == "F":
            a, sep, b = val.partition(" || ")
            if not sep:
                sys.exit("bad F line: " + line)
            cur["f"].append([a.strip(), b.strip()])
        elif key == "G":
            a, sep, b = val.partition(" | ")
            if not sep:
                sys.exit("bad G line: " + line)
            cur["g"].append([a.strip(), b.strip()])
        else:
            sys.exit("unknown line: " + line)
if in_code:
    sys.exit("unclosed code block")

src = (base / "src" / "index.html").read_text(encoding="utf-8")
# every lesson id defined in P must have a deep dive, and vice versa
block = src[src.index("const P=["):src.index("\n];", src.index("const P=["))]
counts = []
for chunk in re.split(r'\n(?=\{id:"p\d+")', block)[1:]:
    counts.append((re.match(r'\{id:"(p\d+)"', chunk).group(1), len(re.findall(r'\{t:"', chunk))))
ids = {f"{p}-{i}" for p, n in counts for i in range(1, n + 1)}
missing = sorted(ids - deep.keys())
extra = sorted(deep.keys() - ids)
print("phases:", counts)
print("lessons:", len(ids), "deep dives:", len(deep))
if missing or extra:
    sys.exit(f"missing={missing} extra={extra}")
for k, d in deep.items():
    if not d["u"] or not d["c"] or not d["v"] or not d["f"] or not d["i"] or not d["g"]:
        sys.exit("incomplete " + k)

js = json.dumps(deep, ensure_ascii=False, separators=(",", ":"))
js = js.replace("</", "<\\/").replace("\u2028", "\\u2028").replace("\u2029", "\\u2029")
marker = "/*DEEP*/{}"
if src.count(marker) != 1:
    sys.exit("marker")
out = src.replace(marker, js)

# interface translations: a JS object literal in src/i18n.js
i18n = (base / "src" / "i18n.js").read_text(encoding="utf-8").strip()
if "</script" in i18n.lower():
    sys.exit("i18n.js must not contain </script")
marker = "/*I18N*/{}"
if out.count(marker) != 1:
    sys.exit("i18n marker")
out = out.replace(marker, i18n)

# content translations: src/<lang>/content.json plus src/<lang>/deep*.txt
def parse_deep_tr(path, into):
    cur = None
    for raw in path.read_text(encoding="utf-8").splitlines():
        line = raw.strip()
        if not line:
            continue
        if line.startswith("@@ "):
            lid = line[3:].strip()
            if lid in into:
                sys.exit(f"duplicate {lid} in {path.name}")
            cur = into[lid] = {}
            continue
        key, _, val = line.partition(": ")
        val = val.strip()
        if key == "U":
            cur.setdefault("u", []).append(val)
        elif key == "H":
            cur["h"] = val
        elif key == "V":
            cur.setdefault("v", []).append(val)
        elif key == "I":
            cur.setdefault("i", []).append(val)
        elif key == "F":
            a, sep, c = val.partition(" || ")
            if not sep:
                sys.exit("bad F line: " + line)
            cur.setdefault("f", []).append([a.strip(), c.strip()])
        else:
            sys.exit(f"unknown line in {path.name}: {line}")

ct = {}
for d in sorted(p for p in (base / "src").iterdir() if p.is_dir() and len(p.name) == 2):
    c = {}
    for f in sorted(d.glob("*.json")):
        for key, val in json.loads(f.read_text(encoding="utf-8")).items():
            c.setdefault(key, {}).update(val)
    dd = {}
    for f in sorted(d.glob("deep*.txt")):
        parse_deep_tr(f, dd)
    bad = sorted(set(dd) - set(deep))
    if bad:
        sys.exit(f"{d.name}: unknown deep ids {bad}")
    for k, v in dd.items():
        for f in ("u", "v", "f", "i"):
            if f in v and len(v[f]) != len(deep[k][f]):
                sys.exit(f"{d.name} {k}: {f} has {len(v[f])} items, English has {len(deep[k][f])}")
    unknown = sorted(set(c.get("les", {})) - ids)
    if unknown:
        sys.exit(f"{d.name}: unknown lesson ids {unknown}")
    c["deep"] = dd
    ct[d.name] = c
    print(f"{d.name}: {len(c.get('les', {}))} lessons, {len(dd)} deep dives, {len(c.get('res', {}))} resources, {len(c.get('notes', {}))} notes")
js = json.dumps(ct, ensure_ascii=False, separators=(",", ":"))
js = js.replace("</", "<\\/").replace("\u2028", "\\u2028").replace("\u2029", "\\u2029")
marker = "/*CT*/{}"
if out.count(marker) != 1:
    sys.exit("content marker")
out = out.replace(marker, js)

(base / "dist").mkdir(exist_ok=True)
(base / "dist" / "index.html").write_text(out, encoding="utf-8")
print("wrote", len(out.encode()), "bytes")
