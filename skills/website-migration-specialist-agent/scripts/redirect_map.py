#!/usr/bin/env python3
"""Check a redirect map before a site migration.

map.csv columns: old, new (paths or full URLs). old.txt and new.txt: one URL or path per line.
Flags: old URLs with no redirect, chains, loops, targets missing from the new site, targets on a host that is not in the
list of new URLs, duplicate sources and too many redirects to the home page. Exit code: 0 nothing found, 1 issues,
2 nothing was checked.

Query strings count: /item?id=1 and /item?id=2 are two old pages. The order of the parts does not matter and tracking
parts (utm_*, gclid, fbclid, ref and the like) are dropped. A row with no query also covers its path with any query.
Many redirect files ignore queries, so --host says what that host can match.

Usage: redirect_map.py map.csv [--old-urls old.txt] [--new-urls new.txt] [--home-share 0.05] [--host netlify]
"""
import argparse
import csv
import sys
import unicodedata
from urllib.parse import urlsplit

TRACKING = {"gclid", "gbraid", "wbraid", "dclid", "fbclid", "msclkid", "yclid", "igshid", "mc_cid", "mc_eid", "_ga", "ref"}

# What a host's redirects can match, from its own documentation (read 31 December 2026). False: the query is ignored.
HOSTS = {
    "netlify": (True, "put the query after the path in _redirects: /item id=1 /red 301. It matches only that exact set of parts"),
    "vercel": (True, 'source reads only the path. Add "has": [{"type": "query", "key": "id", "value": "1"}] to the redirect'),
    "apache": (True, "Redirect and RedirectMatch read only the path. Use mod_rewrite: RewriteCond %{QUERY_STRING} before the RewriteRule"),
    "nginx": (True, "location reads only the path. Use a map on $request_uri or test $arg_id"),
    "cloudflare": (False, "a _redirects file reads only the path. Use a Cloudflare Redirect Rule or code for these rows"),
}


def show(text, most=1000):
    """Text from a file, safe on a screen: one line, no control codes, no hidden characters, not endless."""
    flat = "".join(c for c in " ".join(str(text).split()) if unicodedata.category(c) not in ("Cc", "Cf"))
    return flat[:most]


def clean_query(q):
    parts = [x for x in q.split("&") if x]
    return "&".join(sorted(x for x in parts if (k := x.split("=")[0].lower()) not in TRACKING and not k.startswith("utm_")))


def norm(u):
    """Lower-case path with no last slash, plus the query with its own capitals."""
    u = (u or "").strip()
    if not u:
        return ""
    p = urlsplit(u)
    if p.scheme or p.netloc:
        path, query = p.path, p.query
    else:
        path, _, query = u.split("#")[0].partition("?")
    path = "/" + path.lstrip("/")
    if len(path) > 1:
        path = path.rstrip("/")
    query = clean_query(query)
    return path.lower() + ("?" + query if query else "")


def host_of(u):
    """The host of a full address without www, or nothing for a path."""
    return (urlsplit((u or "").strip()).hostname or "").removeprefix("www.")


def path_of(u):
    return u.split("?")[0]


def target(mapping, u):
    """Where u goes: its own row first, then the row for its path. None when no row covers it."""
    return mapping.get(u) or mapping.get(path_of(u))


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
        while target(mapping, cur):
            hops += 1
            if cur in seen:
                issues.append(("loop", o))
                break
            seen.add(cur)
            cur = target(mapping, cur)
        else:
            if hops:
                issues.append(("chain", f"{o} -> {cur} in {hops + 1} hops"))
    olds = {norm(u) for u in old_urls if norm(u)}
    news = {norm(u) for u in new_urls if norm(u)}
    for o in sorted(olds - news):
        if not target(mapping, o):
            issues.append(("no redirect", o))
    merged = {}
    for o in sorted(olds - set(mapping) - news):
        if "?" in o and path_of(o) in mapping:
            merged.setdefault(path_of(o), []).append(o)
    for path, group in merged.items():
        if len(group) > 1:
            issues.append(("queries merged", f"{len(group)} old URLs such as {group[0]} all go to {mapping[path]}"))
    hosts = {host_of(u) for u in new_urls} - {""}
    if hosts:
        for r in rows:
            if host_of(r.get("new")) not in hosts | {""}:
                issues.append(("other host", f"{norm(r.get('old'))} -> {r['new'].strip()}"))
    if news:
        for o, n in sorted(mapping.items()):
            if n not in news and path_of(n) not in news and not target(mapping, n):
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
        while target(mapping, cur) and cur not in seen:
            seen.add(cur)
            cur = target(mapping, cur)
        out[o] = cur
    return out


def query_note(rows, host=None):
    """(is it an issue, text) about rows that need a query match, or (False, "") when no row does."""
    n = sum("?" in norm(r.get("old")) for r in rows)
    if not n:
        return False, ""
    need = "1 row needs" if n == 1 else f"{n} rows need"
    if host in HOSTS:
        can, how = HOSTS[host]
        return not can, f"{need} a query match on {host}: {how}"
    return False, (f"{need} a query match and many redirect files ignore queries. Test one on the new host first, "
                   f"or name the host: --host {'|'.join(HOSTS)}")


def read_lines(path):
    if not path:
        return []
    with open(path, encoding="utf-8-sig") as f:
        lines = [line.strip() for line in f if line.strip()]
    if not lines:
        raise ValueError(f"{path} holds no URLs")
    return lines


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
    ap.add_argument("--host", choices=[*HOSTS, "other"], help="new host, to check if its redirects can match a query string")
    ap.add_argument("--profile", default=".crew/profile.md", help="crew profile with project facts (default .crew/profile.md; a missing file is fine)")
    a = ap.parse_args(argv)
    a.home_share = _pick(a.home_share, load_profile(a.profile), "redirect_home_share_max", _share, 0.05)
    try:
        with open(a.map, newline="", encoding="utf-8-sig") as f:
            rows = list(csv.DictReader(f))
        if not rows:
            raise ValueError(f"{a.map} has no rows")
        news = read_lines(a.new_urls)
        issues = check(rows, read_lines(a.old_urls), news, a.home_share)
    except (OSError, ValueError, csv.Error) as e:
        print(f"redirect_map: nothing was checked: {e}", file=sys.stderr)
        return 2
    blocked, note = query_note(rows, a.host)
    if blocked:
        issues.append(("host ignores query", note))
    for kind, detail in issues:
        print(f"{kind:<18} {show(detail)}")
    if note and not blocked:
        print(f"note: {note}")
    if not a.old_urls:
        print("not checked: old pages without a redirect. Give --old-urls")
    if not a.new_urls:
        print("not checked: if the targets exist and are on your site. Give --new-urls")
    elif not any(map(host_of, news)) and any(host_of(r.get("new")) for r in rows):
        print("not checked: if the targets are on your own host. Use full URLs in --new-urls")
    print(f"{len(rows)} rows, {len(issues)} issue(s)")
    return 1 if issues else 0


if __name__ == "__main__":
    sys.exit(main())
