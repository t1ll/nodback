#!/usr/bin/env python3
"""Fill the nodback review template with rows.

Usage: python3 fill.py rows.json out.html [template.html]

Image and mock paths in rows (images[].src, before_img, after_img, mock) are relative to
rows.json. The script checks they exist and prints the `files` map to pass to the Artifact
publish, so the page can load them.

rows.json: {"title": "...", "intro": "...", "actions": [...], "rows": [{"id": "s01", "title": "...", ...}]}
Checks ids are unique and present, checks the buttons (`actions` on the page or on a row),
escapes "<" for the inline JSON block, and sets <title>.
"""
import json, pathlib, re, sys

ID = re.compile(r"^[A-Za-z0-9_.:@+-]{1,48}$")
ACT_ID = re.compile(r"^[a-z][a-z0-9_-]{0,23}$")
TONES = {"go", "hold", "stop", "mute", "plain"}

def check_actions(acts, where):
    """Buttons: 1-6 of {id, label, tone?, hint?}. Discuss is built in, so it is not one of them."""
    if not isinstance(acts, list) or not 1 <= len(acts) <= 6:
        sys.exit(f"{where}: actions must be a list of 1 to 6 buttons (Discuss is added by the page)")
    seen = set()
    for a in acts:
        if not isinstance(a, dict): sys.exit(f"{where}: each action is an object with id and label")
        i, label = a.get("id"), a.get("label")
        if not isinstance(i, str) or not ACT_ID.match(i): sys.exit(f"{where}: action id {i!r} must be lowercase letters, digits, _ or - (max 24)")
        if i == "discuss": sys.exit(f"{where}: 'discuss' is built in; leave it out of actions")
        if i in seen: sys.exit(f"{where}: action id {i!r} is used twice")
        seen.add(i)
        if not isinstance(label, str) or not label.strip() or len(label) > 24: sys.exit(f"{where}: action {i!r} needs a label of 1 to 24 characters")
        if a.get("tone", "plain") not in TONES: sys.exit(f"{where}: action {i!r} tone must be one of {', '.join(sorted(TONES))}")
        if not isinstance(a.get("hint", ""), str): sys.exit(f"{where}: action {i!r} hint must be text")
        if not a.get("hint"): print(f"warning: {where}: action {i!r} has no hint; say what you will do when it is chosen", file=sys.stderr)
    if len(acts) > 4: print(f"warning: {where}: {len(acts)} buttons plus Discuss is crowded on a phone", file=sys.stderr)

def main():
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    here = pathlib.Path(__file__).resolve().parent
    tpl = pathlib.Path(sys.argv[3]) if len(sys.argv) > 3 else here.parent / "assets" / "template.html"
    cfg = json.loads(pathlib.Path(sys.argv[1]).read_text(encoding="utf-8"))
    rows = cfg.get("rows") or []
    ids = [r.get("id") for r in rows]
    if not rows: sys.exit("rows.json has no rows")
    bad = [repr(i) for i in ids if not isinstance(i, str) or not ID.match(i)]
    if bad: sys.exit("row ids must be strings of letters, digits or _ . : @ + - (max 48): " + ", ".join(bad))
    if "actions" in cfg: check_actions(cfg["actions"], "page")
    for r in rows:
        if "actions" in r: check_actions(r["actions"], f"row {r.get('id')}")
    if len(set(ids)) != len(ids): sys.exit("row ids must be unique: " + ", ".join(sorted({i for i in ids if ids.count(i) > 1})))
    if not all(r.get("title") for r in rows): sys.exit("every row needs a title")
    if any(not isinstance(r.get("rev", 1), int) or r.get("rev", 1) < 1 for r in rows): sys.exit("rev must be a whole number from 1")
    if len(rows) > 60: print(f"warning: {len(rows)} rows; consider splitting the review", file=sys.stderr)
    cfg.setdefault("title", "Review")
    base = pathlib.Path(sys.argv[1]).resolve().parent
    SRC = re.compile(r"^(?!//)[A-Za-z0-9_\-./]+\.(png|jpe?g|webp|gif|svg|html?)$", re.I)
    files = {}
    for r in rows:
        refs = [m.get("src") for m in (r.get("images") or []) if isinstance(m, dict)]
        refs += [r.get(k) for k in ("before_img", "after_img", "mock")]
        for s in filter(None, refs):
            if not isinstance(s, str) or not SRC.match(s) or ".." in s:
                sys.exit(f"row {r['id']}: {s!r} must be a relative path to a png, jpg, webp, gif, svg or html file")
            if not (base / s).is_file():
                sys.exit(f"row {r['id']}: file not found: {base / s}")
            files[s] = str(base / s)
        if bool(r.get("before_img")) != bool(r.get("after_img")):
            sys.exit(f"row {r['id']}: before_img and after_img go together; use images for a single picture")
    blob = json.dumps(cfg, ensure_ascii=False).replace("<", "\\u003c")
    html = tpl.read_text(encoding="utf-8")
    if 'id="review">' not in html or "<title>REVIEW_TITLE</title>" not in html:
        sys.exit(f"{tpl} is not the nodback template (missing the review JSON block or the REVIEW_TITLE marker)")
    html = re.sub(r'(<script type="application/json" id="review">).*?(</script>)', lambda m: m[1] + "\n" + blob + "\n" + m[2], html, count=1, flags=re.S)
    title = cfg["title"].replace("&", "&amp;").replace("<", "&lt;")
    html = html.replace("<title>REVIEW_TITLE</title>", "<title>" + title + "</title>", 1)
    pathlib.Path(sys.argv[2]).write_text(html, encoding="utf-8")
    print(f"wrote {sys.argv[2]}: {len(rows)} rows")
    if files:
        print("publish these files with the page (Artifact `files`):")
        print(json.dumps(files, indent=1))

if __name__ == "__main__":
    main()
