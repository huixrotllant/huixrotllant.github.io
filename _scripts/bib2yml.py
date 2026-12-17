#!/usr/bin/env python3
"""
Turn _bibliography/publications.bib into _data/publications.yml,
which publications.md renders. Standard library only.

    python3 _scripts/bib2yml.py            # convert
    python3 _scripts/bib2yml.py --hal      # also look up HAL ids by DOI

Fields used (all optional except title/year):
  author, title, journal, volume, pages, year, doi,
  booktitle, editor, publisher, series, isbn, url,
  hal      = {hal-01234567}           HAL deposit
  arxiv    = {2401.01234}             arXiv preprint
  chemrxiv = {10.26434/chemrxiv-...}  ChemRxiv DOI (or full URL)
  pdf      = {papers/2025-foo.pdf}    file in the repo
  code     = {https://github.com/...} code or data
  erratum  = {10.xxxx/...}             DOI of a published erratum (also accepted: correction)
  status   = {submitted}              listed under "Submitted"
  nohal    = {true}                   skip the automatic HAL lookup
Entry types: @article, @incollection / @inbook (chapters), @book (edited books).
"""
import json, os, re, sys, urllib.parse, urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BIB = os.path.join(ROOT, "_bibliography", "publications.bib")
OUT = os.path.join(ROOT, "_data", "publications.yml")
ME = ("Huix-Rotllant", "Huix, M.")          # names shown in bold


# ---------------------------------------------------------------- parsing
def parse_bib(text):
    entries, i = [], 0
    while True:
        m = re.compile(r"@(\w+)\s*\{\s*([^,\s]+)\s*,").search(text, i)
        if not m:
            return entries
        typ, key, j = m.group(1).lower(), m.group(2), m.end()
        if typ in ("comment", "string", "preamble"):
            i = j
            continue
        fields = {}
        while True:
            fm = re.compile(r"\s*(\w+)\s*=\s*").match(text, j)
            if not fm:
                break
            name, j = fm.group(1).lower(), fm.end()
            if text[j] == "{":
                depth, k = 0, j
                while True:
                    if text[k] == "{": depth += 1
                    elif text[k] == "}":
                        depth -= 1
                        if depth == 0: break
                    k += 1
                value, j = text[j + 1:k], k + 1
            elif text[j] == '"':
                k = text.index('"', j + 1)
                value, j = text[j + 1:k], k + 1
            else:
                vm = re.compile(r"[^,}\s]+").match(text, j)
                value, j = vm.group(0), vm.end()
            fields[name] = re.sub(r"\s+", " ", value).strip()
            cm = re.compile(r"\s*,?").match(text, j)
            j = cm.end()
        close = text.index("}", j)
        entries.append({"type": typ, "key": key, **fields})
        i = close + 1


ACCENTS = {"'": "\u0301", "`": "\u0300", "^": "\u0302", '"': "\u0308", "~": "\u0303", "c": "\u0327"}

def latex_to_html(s):
    s = re.sub(r"\$\^\{?([^}$]*)\}?\$", r"<sup>\1</sup>", s)
    s = re.sub(r"\$_\{?([^}$]*)\}?\$", r"<sub>\1</sub>", s)
    s = re.sub(r"\\textsuperscript\{([^}]*)\}", r"<sup>\1</sup>", s)
    s = re.sub(r"\\textsubscript\{([^}]*)\}", r"<sub>\1</sub>", s)
    s = re.sub(r"\\textit\{([^}]*)\}|\\emph\{([^}]*)\}", lambda m: "<i>%s</i>" % (m.group(1) or m.group(2)), s)
    import unicodedata
    s = re.sub(r"\\([`'^\"~c])\{?\\?(\w)\}?",
               lambda m: unicodedata.normalize("NFC", m.group(2) + ACCENTS[m.group(1)]), s)
    s = s.replace("\\&", "&amp;").replace("--", "–").replace("~", " ")
    s = s.replace("{", "").replace("}", "")
    return s.strip()


def split_names(field):
    return [n.strip() for n in re.split(r"\s+and\s+", field) if n.strip()] if field else []


def format_names(names):
    out = []
    for n in names:
        n = latex_to_html(n)
        if "," not in n and " " in n:                      # "First Last" -> "Last, F."
            parts = n.split()
            n = parts[-1] + ", " + " ".join(p[0] + "." for p in parts[:-1])
        out.append({"name": n, "me": any(n.startswith(x) for x in ME)})
    return out


# ---------------------------------------------------------------- HAL lookup
def hal_lookup(dois):
    """Return {doi_lowercase: halId} for DOIs deposited in HAL (one request per 50 DOIs)."""
    found = {}
    dois = sorted(set(d.lower() for d in dois))
    for i in range(0, len(dois), 50):
        chunk = dois[i:i + 50]
        q = "doiId_s:(" + " OR ".join('"%s"' % d for d in chunk) + ")"
        url = ("https://api.archives-ouvertes.fr/search/?wt=json&rows=200&fl=halId_s,doiId_s&q="
               + urllib.parse.quote(q))
        try:
            with urllib.request.urlopen(url, timeout=20) as r:
                for doc in json.load(r)["response"]["docs"]:
                    if doc.get("doiId_s"):
                        found.setdefault(doc["doiId_s"].lower(), doc["halId_s"])
        except Exception as e:                               # never break the build
            print("HAL lookup skipped:", e, file=sys.stderr)
            return found
    return found


# ---------------------------------------------------------------- output
def yaml_str(v):
    return json.dumps(v, ensure_ascii=False)                # JSON strings are valid YAML


def main():
    entries = parse_bib(open(BIB, encoding="utf-8").read())

    if "--hal" in sys.argv:
        need = [e["doi"] for e in entries if e.get("doi") and not e.get("hal") and e.get("nohal") != "true"]
        ids = hal_lookup(need)
        for e in entries:
            if e.get("doi") and not e.get("hal") and e.get("nohal") != "true":
                if ids.get(e["doi"].lower()):
                    e["hal"] = ids[e["doi"].lower()]
        print("HAL ids found:", len(ids), file=sys.stderr)

    groups = {"submitted": [], "articles": [], "chapters": [], "books": []}
    for order, e in enumerate(entries):
        if e.get("status", "").lower() in ("submitted", "preprint", "in preparation"):
            g = "submitted"
        elif e["type"] in ("incollection", "inbook"):
            g = "chapters"
        elif e["type"] == "book":
            g = "books"
        else:
            g = "articles"
        e["_order"] = order
        groups[g].append(e)

    lines = ["# Generated by _scripts/bib2yml.py from _bibliography/publications.bib - do not edit by hand."]
    for items in groups.values():
        items.sort(key=lambda e: (-int(re.sub(r"\D", "", e.get("year", "0")) or 0), e["_order"]))
    # One numbering for the whole list, highest number first (Submitted, Articles, Chapters, Books).
    num = sum(len(v) for v in groups.values())
    for g, items in groups.items():
        lines.append(f"{g}:")
        for e in items:
            e["_num"], num = num, num - 1
        for e in items:
            rec = {
                "num": e["_num"],
                "authors": format_names(split_names(e.get("author"))),
                "editors": format_names(split_names(e.get("editor"))),
                "title": latex_to_html(e.get("title", "")).rstrip("."),
                "venue": latex_to_html(e.get("journal") or e.get("booktitle", "")),
                "series": latex_to_html(e.get("series", "")),
                "publisher": latex_to_html(e.get("publisher", "")),
                "volume": e.get("volume", ""),
                "pages": latex_to_html(e.get("pages", "")),
                "year": e.get("year", ""),
                "doi": e.get("doi", ""),
                "hal": e.get("hal", ""),
                "arxiv": e.get("arxiv", ""),
                "chemrxiv": e.get("chemrxiv", ""),
                "pdf": e.get("pdf", ""),
                "code": e.get("code", ""),
                "erratum": e.get("erratum") or e.get("correction", ""),
                "url": e.get("url", ""),
                "isbn": e.get("isbn", ""),
            }
            first = True
            for k, v in rec.items():
                if v in ("", []):
                    continue
                prefix = "  - " if first else "    "
                first = False
                if k in ("authors", "editors"):
                    lines.append(f"{prefix}{k}:")
                    for a in v:
                        lines.append(f"      - {{name: {yaml_str(a['name'])}, me: {str(a['me']).lower()}}}")
                else:
                    lines.append(f"{prefix}{k}: {yaml_str(v) if isinstance(v, str) else v}")
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    open(OUT, "w", encoding="utf-8").write("\n".join(lines) + "\n")
    print(f"{OUT}: " + ", ".join(f"{k} {len(v)}" for k, v in groups.items()), file=sys.stderr)


if __name__ == "__main__":
    main()
