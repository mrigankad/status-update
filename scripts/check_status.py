#!/usr/bin/env python3
"""Lint a weekly status update written in markdown.

Usage:
    python check_status.py status.md
    python check_status.py status.md --max-words 250

Layout is in references/format-and-examples.md. The checker looks for a
status keyword in the headline, the sections Done, Next, Blockers and Metrics,
an owner and an ask on every blocker, a target on every metric, and the word
limit.

Checks: status keyword in the headline, reason for at risk or off track,
sections present, bullets in Done and Next, owner and ask per blocker, vague
owners, metrics table with a Target column, target values, word limit, and
dashes.

Exit code is always 0. The report prints OK, WARN and FAIL lines and a score.
Score: OK counts 1, WARN counts 0.5, FAIL counts 0, divided by all checks.
"""
import argparse
import re

DASH_RE = re.compile("[" + chr(0x2013) + chr(0x2014) + "]")
STATUS_RE = re.compile(r"(?i)\b(on track|at risk|off track)\b")
HEADING_RE = re.compile(r"^(#{1,6})\s+(.+?)\s*$")
BULLET_RE = re.compile(r"^\s*(?:[-*+]|\d+[.)])\s+(.*)$")
OWNER_RE = re.compile(r"(?i)\bowner\s*:\s*(.*?)(?=\.?\s*\bask\s*:|$)")
ASK_RE = re.compile(r"(?i)\bask\s*:\s*(.*)$")
TARGET_WORD_RE = re.compile(r"(?i)\btarget\b\s*[:\-]?\s*(\S.*)?$")
VAGUE_OWNERS = {"team", "everyone", "all", "tbd", "tbc", "someone", "anyone", "n/a", "none", ""}
VAGUE_TARGETS = {"tbd", "tbc", "?", "-", "n/a", ""}
SECTIONS = [
    ("Done", r"^done\b|\bdone\b"),
    ("Next", r"^next\b"),
    ("Blockers", r"blocker|risk"),
    ("Metrics", r"metric|kpi|measure"),
]


class Report:
    def __init__(self):
        self.rows = []

    def add(self, status, msg):
        self.rows.append((status, msg))

    def score(self):
        total = len(self.rows)
        if not total:
            return 0
        ok = sum(1 for s, _ in self.rows if s == "OK")
        warn = sum(1 for s, _ in self.rows if s == "WARN")
        return round(100 * (ok + 0.5 * warn) / total)

    def print(self):
        for status, msg in self.rows:
            print(f"{status:<4} {msg}")
        print(f"Score: {self.score()}/100")


def split_sections(lines):
    """Map each H2 or H3 heading title to the lines under it, up to the next heading of same or higher rank."""
    sections = []
    for idx, line in enumerate(lines):
        m = HEADING_RE.match(line)
        if m and len(m.group(1)) >= 2:
            sections.append({"title": m.group(2), "level": len(m.group(1)), "start": idx})
    for k, sec in enumerate(sections):
        end = len(lines)
        for nxt in sections[k + 1:]:
            if nxt["level"] <= sec["level"]:
                end = nxt["start"]
                break
        sec["end"] = end
        sec["body"] = lines[sec["start"] + 1:end]
    return sections


def find_section(sections, pattern):
    for sec in sections:
        if re.search(pattern, sec["title"], re.I):
            return sec
    return None


def parse_table(body):
    """Return (header cells, data rows) for the first markdown table in body."""
    rows = []
    for line in body:
        stripped = line.strip()
        if stripped.startswith("|") and stripped.endswith("|"):
            cells = [c.strip() for c in stripped.strip("|").split("|")]
            if all(re.fullmatch(r":?-{2,}:?", c) for c in cells if c):
                continue
            rows.append(cells)
    if not rows:
        return None, []
    return rows[0], rows[1:]


def count_words(text):
    return len([w for w in text.split() if re.search(r"[A-Za-z0-9]", w)])


def main():
    ap = argparse.ArgumentParser(description="Lint a weekly status update.")
    ap.add_argument("status", help="path to the status markdown file")
    ap.add_argument("--max-words", type=int, default=250, help="word limit (default 250)")
    args = ap.parse_args()

    report = Report()
    try:
        with open(args.status, encoding="utf-8") as f:
            text = f.read()
    except OSError as exc:
        report.add("FAIL", f"cannot read file: {exc}")
        report.print()
        return

    lines = text.splitlines()
    sections = split_sections(lines)

    # 1. Status keyword in the headline (first non-heading line with text, near the top)
    headline = None
    top = [ln for ln in lines if ln.strip()][:6]
    for ln in top:
        if STATUS_RE.search(ln):
            headline = ln
            break
    if headline is None:
        report.add("FAIL", "no status keyword in the headline: write On track, At risk or Off track")
    else:
        status = STATUS_RE.search(headline).group(1).lower()
        report.add("OK", f"status keyword in headline: {status}")
        reason = STATUS_RE.sub("", headline)
        reason = re.sub(r"[*_:.\-|#]", " ", reason)
        reason_words = count_words(reason)
        if status in ("at risk", "off track"):
            if reason_words >= 4:
                report.add("OK", f"{status} headline gives a reason")
            else:
                report.add("FAIL", f"'{status}' headline needs a reason in one sentence")
        else:
            report.add("OK", "on track headline")

    # 2. Required sections
    found = {}
    for name, pattern in SECTIONS:
        sec = find_section(sections, pattern)
        found[name] = sec
        if sec is None:
            report.add("FAIL", f"missing section: {name}")
        else:
            report.add("OK", f"section present: {name}")

    # 3. Done and Next have bullets
    for name in ("Done", "Next"):
        sec = found[name]
        if sec is not None:
            bullets = [ln for ln in sec["body"] if BULLET_RE.match(ln)]
            if bullets:
                report.add("OK", f"{name} has {len(bullets)} item(s)")
            else:
                report.add("WARN", f"{name} has no bullet items")

    # 4. Blockers: owner and ask on every bullet
    blockers = found["Blockers"]
    if blockers is not None:
        items = [BULLET_RE.match(ln).group(1) for ln in blockers["body"] if BULLET_RE.match(ln)]
        body_text = " ".join(blockers["body"]).strip()
        if not items:
            if re.search(r"(?i)\bnone\b|no blockers|nothing", body_text):
                report.add("OK", "Blockers says none")
            else:
                report.add("WARN", "Blockers has no items and does not say none")
        for item in items:
            label = item[:50]
            owner_m = OWNER_RE.search(item)
            ask_m = ASK_RE.search(item)
            owner = owner_m.group(1).strip(" .") if owner_m else ""
            ask = ask_m.group(1).strip(" .") if ask_m else ""
            if not owner_m or not owner:
                report.add("FAIL", f"blocker has no owner: {label}")
            elif owner.lower() in VAGUE_OWNERS:
                report.add("WARN", f"blocker owner is vague ('{owner}'): {label}")
            else:
                report.add("OK", f"blocker has owner ({owner}): {label}")
            if not ask_m or not ask:
                report.add("FAIL", f"blocker has no ask: {label}")
            elif len(ask.split()) < 3:
                report.add("WARN", f"blocker ask is too vague ('{ask}'): {label}")
            else:
                report.add("OK", f"blocker has ask: {label}")

    # 5. Metrics: every metric has a target
    metrics = found["Metrics"]
    if metrics is not None:
        header, rows = parse_table(metrics["body"])
        bullets = [BULLET_RE.match(ln).group(1) for ln in metrics["body"] if BULLET_RE.match(ln)]
        if header is not None:
            names = [h.lower() for h in header]
            if "target" not in names:
                report.add("FAIL", "metrics table has no Target column")
            else:
                t_idx = names.index("target")
                if not rows:
                    report.add("WARN", "metrics table has a header but no rows")
                for row in rows:
                    metric = row[0] if row else "?"
                    cell = row[t_idx] if len(row) > t_idx else ""
                    if cell.strip().lower() in VAGUE_TARGETS:
                        report.add("FAIL", f"metric has no target: {metric}")
                    elif re.search(r"\d", cell):
                        report.add("OK", f"metric has target ({cell}): {metric}")
                    else:
                        report.add("WARN", f"metric target is not a number: {metric} ({cell})")
        for item in bullets:
            m = TARGET_WORD_RE.search(item)
            if m and m.group(1) and re.search(r"\d", m.group(1)):
                report.add("OK", f"metric bullet has target: {item[:40]}")
            else:
                report.add("FAIL", f"metric bullet has no target: {item[:40]}")
        if header is None and not bullets:
            if re.search(r"(?i)\bnone\b|not tracked", " ".join(metrics["body"])):
                report.add("OK", "Metrics says none tracked")
            else:
                report.add("WARN", "Metrics has no metrics and does not say none")

    # 6. Word limit
    words = count_words(text)
    if words > args.max_words:
        report.add("FAIL", f"{words} words, limit is {args.max_words}; cut {words - args.max_words}")
    else:
        report.add("OK", f"{words} words, limit is {args.max_words}")

    # 7. Dashes
    dash_lines = [i + 1 for i, ln in enumerate(lines) if DASH_RE.search(ln)]
    if dash_lines:
        report.add("WARN", f"dash characters on lines {', '.join(map(str, dash_lines[:5]))}; use commas or colons")
    else:
        report.add("OK", "no en or em dashes")

    report.print()


if __name__ == "__main__":
    main()
