#!/usr/bin/env python3
"""Small helper for a GEDCOM family tree. Python 3.8+, nothing to install.

  python3 tree.py check     tree.ged              look for damage and impossible dates
  python3 tree.py find      tree.ged "mary byrne" find people by any part of their name
  python3 tree.py show      tree.ged I12          everything recorded about one person
  python3 tree.py ancestors tree.ged I1           direct line, numbered (2 = father, 3 = mother...)
  python3 tree.py gaps      tree.ged I1           direct-line facts that are missing or have no source
  python3 tree.py weakest   tree.ged I1           parent links to check first: least proof, most ancestors behind
  python3 tree.py backup    tree.ged              dated copy in backups/ (do this before every edit)
  python3 tree.py share     tree.ged out.ged      copy with living people and private notes removed
  python3 tree.py page      tree.ged out.html     one-file web page to browse; living people hidden
                                                  (add --include-living for a private copy)

Nothing here ever changes your tree file. "Living" is a cautious guess: always look before you share.
"""
import datetime, json, os, re, shutil, sys

LINE = re.compile(r"^\s*(\d+)\s+(?:@([^@]+)@\s+)?([A-Za-z0-9_]+)(?: (.*))?$")
POINTER = re.compile(r"^@([^@#][^@]*)@$")
THIS_YEAR = datetime.date.today().year
LIVING_YEARS = 110      # born within this many years and no death recorded = treated as living
FACTS = {"BIRT": "Born", "BAPM": "Baptised", "CHR": "Baptised", "DEAT": "Died", "BURI": "Buried",
         "OCCU": "Occupation", "RESI": "Lived", "CENS": "Census", "EMIG": "Emigrated", "IMMI": "Arrived"}


class Node:
    def __init__(self, level, xref, tag, value, line):
        self.level, self.xref, self.tag, self.value, self.line, self.kids = level, xref, tag, value, line, []

    def all(self, *tags): return [k for k in self.kids if k.tag in tags]
    def first(self, tag): return next((k for k in self.kids if k.tag == tag), None)
    def get(self, tag):
        k = self.first(tag)
        return k.value.strip() if k else ""

    def text(self):
        out = self.value
        for k in self.kids:
            if k.tag == "CONT": out += "\n" + k.value
            elif k.tag == "CONC": out += k.value
        return out

    def walk(self):
        yield self
        for k in self.kids: yield from k.walk()


class Tree:
    def __init__(self, path):
        data = open(path, "rb").read()
        self.errors, self.records, self.by_id = [], [], {}
        if data[:2] in (b"\xff\xfe", b"\xfe\xff"): text = data.decode("utf-16")
        else:
            try: text = data.decode("utf-8-sig")
            except UnicodeDecodeError:
                text = data.decode("cp1252", "replace")
                self.errors.append("File is not UTF-8, so accented letters may be wrong. Re-export it as UTF-8.")
        stack = []
        for n, raw in enumerate(re.split(r"\r\n|\r|\n", text), 1):
            if not raw.strip(): continue
            m = LINE.match(raw)
            if not m:
                self.errors.append("Line %d is not valid GEDCOM: %s" % (n, raw[:60])); continue
            node = Node(int(m[1]), m[2], m[3].upper(), m[4] or "", n)
            if node.level > len(stack):
                self.errors.append("Line %d skips a level: %s" % (n, raw[:60]))
            stack = stack[:node.level]
            if node.level == 0 or not stack:
                self.records.append(node)
                if node.xref:
                    if node.xref in self.by_id: self.errors.append("Line %d: ID @%s@ is used twice" % (n, node.xref))
                    else: self.by_id[node.xref] = node
            else: stack[-1].kids.append(node)
            stack.append(node)
        self.people = {k: r for k, r in self.by_id.items() if r.tag == "INDI"}
        self.fams = {k: r for k, r in self.by_id.items() if r.tag == "FAM"}
        self._living = {}

    # ---- relationships
    def ids(self, rec, *tags):
        return [m[1] for k in rec.all(*tags) for m in [POINTER.match(k.value.strip())] if m]

    def families(self, pid, tag): return [f for f in self.ids(self.people[pid], tag) if f in self.fams]

    def members(self, fid, *tags): return [p for p in self.ids(self.fams[fid], *tags) if p in self.people]

    def parents(self, pid):
        """(father, mother) from the first parent family; either may be None."""
        for f in self.families(pid, "FAMC"):
            return tuple((self.members(f, t) or [None])[0] for t in ("HUSB", "WIFE"))
        return (None, None)

    def children(self, pid): return [c for f in self.families(pid, "FAMS") for c in self.members(f, "CHIL")]

    # ---- people
    def name(self, pid):
        return re.sub(r"\s+", " ", self.people[pid].get("NAME").replace("/", " ")).strip() or "(no name)"

    def years(self, pid, *tags):
        return [int(y) for e in self.people[pid].all(*tags) for y in re.findall(r"\b(1\d{3}|20\d\d)\b", e.get("DATE"))]

    def label(self, pid):
        b, d = self.years(pid, "BIRT", "BAPM", "CHR"), self.years(pid, "DEAT", "BURI")
        life = " (%s-%s)" % (b[0] if b else "?", d[0] if d else ("" if self.living(pid) else "?"))
        return self.name(pid) + life + " @%s@" % pid

    def dead(self, pid):
        p = self.people[pid]
        return any(e.kids or e.value.strip().upper() == "Y" for e in p.all("DEAT", "BURI", "CREM"))

    def latest_birth(self, pid, seen=()):
        """Latest year this person can have been born, from their own date or their descendants'. None = no idea."""
        own = self.years(pid, "BIRT", "BAPM", "CHR")
        if own: return max(own)
        if pid in seen: return None
        kids = [self.latest_birth(c, tuple(seen) + (pid,)) for c in self.children(pid)]
        kids = [k for k in kids if k]
        return min(kids) - 13 if kids else None

    def living(self, pid):
        if pid not in self._living:
            y = self.latest_birth(pid)
            self._living[pid] = not self.dead(pid) and (y is None or y >= THIS_YEAR - LIVING_YEARS)
        return self._living[pid]

    def ancestors(self, pid):
        out, queue = [], [(1, pid)]
        while queue:
            n, p = queue.pop(0)
            if n.bit_length() > 25: raise SystemExit("Stopped: someone seems to be their own ancestor. Run check.")
            out.append((n, p))
            queue += [(2 * n + i, q) for i, q in enumerate(self.parents(p)) if q]
        return out


def check(t):
    bad, warn = list(t.errors), []
    trailers = [r for r in t.records if r.tag == "TRLR"]
    if len(trailers) != 1 or t.records[-1].tag != "TRLR": bad.append("The file should end with exactly one '0 TRLR' line")
    if not t.records or t.records[0].tag != "HEAD": bad.append("The file should start with '0 HEAD'")
    for r in t.records:
        for k in r.walk():
            m = POINTER.match(k.value.strip())
            if m and k.tag not in ("CONT", "CONC"):
                if m[1] not in t.by_id: bad.append("Line %d points to @%s@, which doesn't exist" % (k.line, m[1]))
    for fid, f in t.fams.items():
        for tags, back in ((("HUSB", "WIFE"), "FAMS"), (("CHIL",), "FAMC")):
            for p in t.members(fid, *tags):
                if fid not in t.ids(t.people[p], back):
                    bad.append("Family @%s@ lists %s, but their record has no %s link back" % (fid, t.label(p), back))
    for p, r in t.people.items():
        for tag, there in (("FAMS", ("HUSB", "WIFE")), ("FAMC", ("CHIL",))):
            for f in t.families(p, tag):
                if p not in t.ids(t.fams[f], *there): bad.append("%s links to family @%s@, which doesn't list them" % (t.label(p), f))
    # loops
    state = {}
    for start in t.people:
        stack = [(start, False)]
        while stack:
            p, done = stack.pop()
            if done: state[p] = 2; continue
            if state.get(p) == 2: continue
            state[p] = 1; stack.append((p, True))
            for f in t.families(p, "FAMC"):
                for q in t.members(f, "HUSB", "WIFE"):
                    if state.get(q) == 1: bad.append("%s is recorded as their own ancestor" % t.label(q))
                    elif not state.get(q): stack.append((q, False))
    for p in t.people:
        b, d = t.years(p, "BIRT"), t.years(p, "DEAT")
        if b and d and max(d) < min(b): warn.append("%s died before they were born" % t.label(p))
        if b and d and min(d) - max(b) > 105: warn.append("%s lived past 105: check for two people merged into one" % t.label(p))
        if not b: continue
        for f in t.families(p, "FAMC"):
            for tag, oldest in (("HUSB", 75), ("WIFE", 50)):
                for q in t.members(f, tag):
                    pb, pd = t.years(q, "BIRT"), t.years(q, "DEAT")
                    if pb and max(b) - min(pb) < 14: warn.append("%s is under 14 at the birth of %s" % (t.label(q), t.label(p)))
                    elif pb and min(b) - max(pb) > oldest: warn.append("%s is over %d at the birth of %s" % (t.label(q), oldest, t.label(p)))
                    if pd and min(b) > max(pd) + (tag == "HUSB"): warn.append("%s died before %s was born" % (t.label(q), t.label(p)))
    print("%d people, %d families" % (len(t.people), len(t.fams)))
    for title, items in (("PROBLEMS (fix, or restore your backup)", bad), ("WORTH A LOOK", warn)):
        if items: print("\n%s: %d" % (title, len(items))); print("\n".join("  - " + i for i in items))
    if not bad: print("\nThe file is sound.")
    return 1 if bad else 0


def find(t, query):
    words = query.lower().split()
    hits = [p for p, r in t.people.items()
            if all(w in " ".join(k.value for n in r.all("NAME") for k in n.walk()).lower() for w in words)]
    print("\n".join(t.label(p) for p in hits) or "Nobody found. Try fewer letters or another spelling.")


def show(t, pid):
    print(t.label(pid) + ("   [treated as living]" if t.living(pid) else ""))
    for who, p in zip(("Father", "Mother"), t.parents(pid)):
        if p: print("  %s: %s" % (who, t.label(p)))
    for f in t.families(pid, "FAMS"):
        for s in t.members(f, "HUSB", "WIFE"):
            if s != pid: print("  Spouse/partner: %s (family @%s@)" % (t.label(s), f))
        for c in t.members(f, "CHIL"): print("    Child: " + t.label(c))
    print("\nRecord as stored:")
    for k in t.people[pid].walk():
        print("  %s%s %s%s" % ("  " * k.level, k.tag, k.value, "   (line %d)" % k.line if k.level < 2 else ""))


def gaps(t, pid):
    def grade(events):
        if not events: return "MISSING"
        return "sourced" if any(k.tag == "SOUR" for e in events for k in e.walk()) else "NO SOURCE"
    print("%-5s %-46s %-10s %-10s %-10s" % ("No.", "Person", "Birth", "Marriage", "Death"))
    for n, p in t.ancestors(pid):
        r = t.people[p]
        fams = [t.fams[f] for f in t.families(p, "FAMS")]
        if n > 1:   # only the marriage that leads down to the starting person
            child = dict(t.ancestors(pid))[n // 2]
            fams = [t.fams[f] for f in t.families(child, "FAMC")[:1]]
        marr = grade([m for f in fams for m in f.all("MARR")]) if fams else "-"
        print("%-5d %-46s %-10s %-10s %-10s" % (n, t.label(p)[:46], grade(r.all("BIRT", "BAPM", "CHR")), marr,
              "-" if t.living(p) else grade(r.all("DEAT", "BURI"))))


DOUBT = re.compile(r"\b(?:PROBABL[EY]|POSSIBL[EY]|LEAD|UNPROVEN|UNCERTAIN|CONFLICT)\b")   # capitals only: these are labels


def weakest(t, pid):
    """An ancestor is only as good as the parent links below them, so rank links by doubt and by who depends on them."""
    line = dict(t.ancestors(pid))
    def behind(n): return 1 + sum(behind(m) for m in (2 * n, 2 * n + 1) if m in line)
    def sourced(events): return any(k.tag == "SOUR" for e in events for k in e.walk())
    rows = []
    for n, p in line.items():
        if not any(m in line for m in (2 * n, 2 * n + 1)): continue
        fid = t.families(p, "FAMC")[0]
        fam, child = t.fams[fid], t.people[p]
        link = next(k for k in child.all("FAMC") if k.value.strip() == "@%s@" % fid)
        notes = [x.text() for rec in (fam, link) for x in rec.all("NOTE")]
        said = [" ".join(x[max(0, m.start() - 60):m.end() + 60].split()) for x in notes for m in [DOUBT.search(x)] if m]
        if said: grade, why = 0, "doubt noted"
        elif not (sourced(child.all("BIRT", "BAPM", "CHR")) or sourced([fam, link])): grade, why = 1, "no source"
        else: grade, why = 2, "has a source"
        rows.append((grade, -sum(behind(m) for m in (2 * n, 2 * n + 1) if m in line), n, p, why, said))
    print("%-16s %-7s %s" % ("Parent link", "Behind", "Child and parents"))
    for grade, minus, n, p, why, said in sorted(rows):
        print("%-16s %-7d %s  <-  %s" % (why, -minus, t.label(p), " and ".join(t.name(q) for q in t.parents(p) if q)))
        if said: print(" " * 25 + "note: ..." + said[0] + "...")
    print("\n'Behind' is how many ancestors are lost if that link is wrong. 'Has a source' only means one is attached:"
          "\nopen it and see whether it names the parents. 'Doubt noted' may turn out to be about something else: read the note.")


def bios(rec): return [n.text()[4:].strip() for n in rec.all("NOTE") if n.text().startswith("BIO:")]


def share(t, out):
    """Allow-list export: only names, dates, places and BIO: notes of people who are clearly dead."""
    L = ["0 HEAD", "1 SOUR family-tree-starter", "1 GEDC", "2 VERS 5.5.1", "2 FORM LINEAGE-LINKED", "1 CHAR UTF-8",
         "1 SUBM @SUB1@", "0 @SUB1@ SUBM", "1 NAME Private"]

    def event(e, value=False):
        L.append("1 " + e.tag + (" " + e.value if value or e.value == "Y" else ""))
        L.extend("2 %s %s" % (k.tag, k.value) for k in e.all("DATE", "PLAC"))
    hidden = 0
    for p, r in t.people.items():
        L.append("0 @%s@ INDI" % p)
        if t.living(p): hidden += 1; L.append("1 NAME Living //")
        else:
            L.append("1 NAME " + r.get("NAME"))
            if r.get("SEX"): L.append("1 SEX " + r.get("SEX"))
            for e in r.all("BIRT", "BAPM", "CHR", "DEAT", "BURI"): event(e)
            for e in r.all("OCCU"): event(e, True)
            for b in bios(r):
                first, *rest = b.split("\n")
                L.append("1 NOTE " + first); L.extend("2 CONT " + x for x in rest)
        L.extend("1 %s @%s@" % (tag, f) for tag in ("FAMC", "FAMS") for f in t.families(p, tag))
    for f, r in t.fams.items():
        L.append("0 @%s@ FAM" % f)
        for tag in ("HUSB", "WIFE", "CHIL"): L.extend("1 %s @%s@" % (tag, p) for p in t.members(f, tag))
        couple = t.members(f, "HUSB", "WIFE")
        if couple and not any(t.living(p) for p in couple):
            for e in r.all("MARR"): event(e)
    L.append("0 TRLR")
    write_new(out, "\n".join(L) + "\n")
    print("%d people hidden as living, %d shown. Read it through before you send it to anyone." % (hidden, len(t.people) - hidden))


PAGE = """<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width">
<meta name="robots" content="noindex"><title>Family tree</title><style>
body{font:17px/1.5 Georgia,serif;margin:0 auto;max-width:44rem;padding:1.5rem;color:#26231f;background:#faf8f3}
input{font:inherit;width:100%;box-sizing:border-box;padding:.6rem;border:1px solid #998f80;border-radius:6px;background:#fff;color:inherit}
button{font:inherit;border:0;background:none;color:#1d5a49;text-decoration:underline;padding:.3rem 0;cursor:pointer;text-align:left}
#list button{display:block}dt{font-weight:bold;margin-top:.8rem}dd{margin:0}h2{margin-bottom:0}.bio{white-space:pre-line}
@media(prefers-color-scheme:dark){body{background:#1d1c1a;color:#eee8dc}input{background:#2a2825}button{color:#8fd0ba}}
</style><h1>Family tree</h1><label for="q">Search by name</label><input id="q" autocomplete="off">
<div id="list"></div><main id="who" aria-live="polite"></main><script>
const P=__DATA__,$=i=>document.getElementById(i),el=(t,x)=>{const e=document.createElement(t);e.textContent=x||'';return e};
const link=i=>{const b=el('button',P[i].n+(P[i].y?' '+P[i].y:''));b.onclick=()=>{location.hash=encodeURIComponent(i)};return b};
function show(){const i=decodeURIComponent(location.hash.slice(1)),p=P[i],w=$('who');w.replaceChildren();if(!p)return;
$('list').replaceChildren();$('q').value='';w.append(el('h2',p.n));for(const b of p.b){const e=el('p',b);e.className='bio';w.append(e)}
const d=el('dl');for(const[k,v]of p.f){d.append(el('dt',k),el('dd',v))}
for(const[k,v]of p.r)if(v.length){d.append(el('dt',k));for(const x of v){const e=el('dd');e.append(link(x));d.append(e)}}w.append(d);scrollTo(0,0)}
$('q').oninput=e=>{const q=e.target.value.toLowerCase().split(/\\s+/).filter(Boolean);
$('list').replaceChildren(...(q.length?Object.keys(P).filter(i=>q.every(w=>P[i].n.toLowerCase().includes(w))).slice(0,40).map(link):[]))};
onhashchange=show;if(!location.hash)location.hash=encodeURIComponent(__START__);show();</script></html>"""


def page(t, out, include_living):
    data = {}
    for p, r in t.people.items():
        hide = t.living(p) and not include_living
        facts = [] if hide else [(FACTS[e.tag], ", ".join(x for x in (e.value if e.value != "Y" else "", e.get("DATE"), e.get("PLAC")) if x))
                                 for e in r.kids if e.tag in FACTS]
        partners, kids = [], []
        for f in t.families(p, "FAMS"):
            couple = t.members(f, "HUSB", "WIFE")
            partners += [s for s in couple if s != p]; kids += t.members(f, "CHIL")
            if include_living or not any(t.living(s) for s in couple):
                facts += [("Married", ", ".join(x for x in (m.get("DATE"), m.get("PLAC")) if x)) for m in t.fams[f].all("MARR")]
        sibs = [c for f in t.families(p, "FAMC") for c in t.members(f, "CHIL") if c != p]
        lab = t.label(p)
        data[p] = {"n": "Living person" if hide else t.name(p), "y": "" if hide else lab[len(t.name(p)):].split(" @")[0].strip(),
                   "f": [x for x in facts if x[1]], "b": [] if hide else bios(r),
                   "r": [("Parents", [q for q in t.parents(p) if q]), ("Partners", partners), ("Children", kids), ("Brothers and sisters", sibs)]}
    safe = lambda v: json.dumps(v, ensure_ascii=False).replace("<", "\\u003c").replace("\u2028", "").replace("\u2029", "")
    start = next(iter(data), "")
    write_new(out, PAGE.replace("__START__", safe(start)).replace("__DATA__", safe(data)))
    print("Open it in a web browser." + (" It shows LIVING people: keep it private." if include_living else " Living people are hidden."))


def write_new(path, text):
    if os.path.exists(path): raise SystemExit("%s already exists. Pick a new name, or delete it first." % path)
    with open(path, "w", encoding="utf-8") as f: f.write(text)
    print("Wrote " + path)


def backup(path):
    folder = os.path.join(os.path.dirname(os.path.abspath(path)), "backups")
    os.makedirs(folder, exist_ok=True)
    dest = os.path.join(folder, "%s.%s" % (os.path.basename(path), datetime.datetime.now().strftime("%Y%m%d_%H%M%S_%f")))
    shutil.copy2(path, dest); print("Backup: " + dest)


def main(a):
    need = {"check": 2, "backup": 2, "find": 3, "show": 3, "ancestors": 3, "gaps": 3, "weakest": 3, "share": 3, "page": 3}
    include = "--include-living" in a
    a = [x for x in a if x != "--include-living"]
    if len(a) < 2 or a[0] not in need or len(a) != need[a[0]]: print(__doc__); return 2
    if include and a[0] != "page": print("--include-living only works with page."); return 2
    if not os.path.isfile(a[1]): print("Can't find the file " + a[1]); return 2
    if a[0] == "backup": backup(a[1]); return 0
    t = Tree(a[1])
    if a[0] == "check": return check(t)
    if a[0] == "find": find(t, a[2]); return 0
    if a[0] == "share": share(t, a[2]); return 0
    if a[0] == "page": page(t, a[2], include); return 0
    pid = a[2].strip("@")
    if pid not in t.people: print("No person with ID %s. Use find to get the ID." % pid); return 2
    if a[0] == "show": show(t, pid)
    if a[0] == "gaps": gaps(t, pid)
    if a[0] == "weakest": weakest(t, pid)
    if a[0] == "ancestors":
        for n, p in t.ancestors(pid): print("%s%d. %s" % ("  " * (n.bit_length() - 1), n, t.label(p)))
    return 0


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"): sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    sys.exit(main(sys.argv[1:]))
