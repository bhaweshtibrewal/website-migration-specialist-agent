#!/usr/bin/env python3
"""Check a redirect map before a site migration.

map.csv columns: old, new (paths or full URLs). old.txt and new.txt: one URL or path per line.
Flags: old URLs with no redirect, chains, loops, targets missing from the new site, duplicate sources and too many
redirects to the home page.

Usage: redirect_map.py map.csv [--old-urls old.txt] [--new-urls new.txt] [--home-share 0.05]
"""
import argparse
import csv
import sys
from urllib.parse import urlsplit


def norm(u):
    u = (u or "").strip()
    if not u:
        return ""
    p = urlsplit(u)
    path = p.path if (p.scheme or p.netloc) else u.split("?")[0].split("#")[0]
    path = "/" + path.lstrip("/")
    if len(path) > 1:
        path = path.rstrip("/")
    return path.lower()


def check(rows, old_urls=(), new_urls=(), home_share=0.05):
    issues, mapping = [], {}
    for r in rows:
        o, n = norm(r.get("old")), norm(r.get("new"))
        if not o or not n:
            issues.append(("empty row", f"{r}"))
            continue
        if o in mapping and mapping[o] != n:
            issues.append(("duplicate source", o))
        if o == n:
            issues.append(("self redirect", o))
            continue
        mapping[o] = n
    for o in mapping:
        seen, cur, hops = {o}, mapping[o], 0
        while cur in mapping:
            hops += 1
            if cur in seen:
                issues.append(("loop", o))
                break
            seen.add(cur)
            cur = mapping[cur]
        else:
            if hops:
                issues.append(("chain", f"{o} -> {cur} in {hops + 1} hops"))
    olds = {norm(u) for u in old_urls if norm(u)}
    news = {norm(u) for u in new_urls if norm(u)}
    for o in sorted(olds - set(mapping) - news):
        issues.append(("no redirect", o))
    if news:
        for o, n in sorted(mapping.items()):
            if n not in news and n not in mapping:
                issues.append(("missing target", f"{o} -> {n}"))
    home = sum(1 for n in mapping.values() if n == "/")
    if mapping and home / len(mapping) > home_share:
        issues.append(("home page dumping", f"{home} of {len(mapping)} redirects go to /"))
    return issues


def final_map(rows):
    """Collapse chains so every old URL points straight at its final target."""
    mapping = {norm(r["old"]): norm(r["new"]) for r in rows if norm(r.get("old")) and norm(r.get("new"))}
    out = {}
    for o in mapping:
        cur, seen = mapping[o], {o}
        while cur in mapping and cur not in seen:
            seen.add(cur)
            cur = mapping[cur]
        out[o] = cur
    return out


def read_lines(path):
    if not path:
        return []
    with open(path, encoding="utf-8") as f:
        return [line.strip() for line in f if line.strip()]


MEMBER = "website-migration-specialist-agent"


def load_profile(path, member=MEMBER):
    """Key: value facts from the crew profile and this member's file beside it (.crew/<member>.md).

    A missing folder or file gives an empty dict, so the script runs the same with no .crew/ at all.
    Only plain keys are read; secrets never belong in these files.
    """
    import os
    import re
    facts = {}
    if not path:
        return facts
    folder = os.path.dirname(os.path.abspath(path))
    for p in (path, os.path.join(folder, member + ".md")):
        try:
            with open(p, encoding="utf-8") as fh:
                for line in fh:
                    m = re.match(r"^([a-z][a-z0-9_]*):[ \t]*(.*?)\s*$", line)
                    if m and m.group(2):
                        facts[m.group(1)] = m.group(2)
        except (OSError, UnicodeDecodeError):
            continue
    return facts


def _pick(cli, facts, key, cast, default):
    """Command-line value first, then the profile key, then the built-in default."""
    if cli is not None:
        return cli
    try:
        return cast(facts[key])
    except (KeyError, ValueError, TypeError):
        return default


def _share(value):
    """The profile key is a percent: 5, "5%" or "5 percent" becomes 0.05 and 0.5 becomes 0.005."""
    x = float(str(value).lower().replace("percent", "").replace("%", "").strip())
    return x / 100


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("map")
    ap.add_argument("--old-urls")
    ap.add_argument("--new-urls")
    ap.add_argument("--home-share", type=float, default=None, help="largest share of mapped URLs that may go to the home page (profile key redirect_home_share_max as a percent, default 0.05)")
    ap.add_argument("--profile", default=".crew/profile.md", help="crew profile with project facts (default .crew/profile.md; a missing file is fine)")
    a = ap.parse_args(argv)
    a.home_share = _pick(a.home_share, load_profile(a.profile), "redirect_home_share_max", _share, 0.05)
    with open(a.map, newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    issues = check(rows, read_lines(a.old_urls), read_lines(a.new_urls), a.home_share)
    for kind, detail in issues:
        print(f"{kind:<18} {detail}")
    print(f"{len(rows)} rows, {len(issues)} issue(s)")
    return 1 if issues else 0


if __name__ == "__main__":
    sys.exit(main())
