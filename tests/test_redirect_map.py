import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "skills" / "website-migration-specialist-agent" / "scripts"))
import redirect_map as R  # noqa: E402


def kinds(issues):
    return sorted({k for k, _ in issues})


def test_clean_map():
    rows = [{"old": "/about-us/", "new": "/about"}, {"old": "/Blog/Post-1", "new": "/blog/post-1-new"}]
    assert R.check(rows, ["/about-us", "/blog/post-1"], ["/about", "/blog/post-1-new", "/"]) == []


def test_chain_and_loop():
    rows = [{"old": "/a", "new": "/b"}, {"old": "/b", "new": "/c"}, {"old": "/x", "new": "/y"}, {"old": "/y", "new": "/x"}]
    k = kinds(R.check(rows))
    assert "chain" in k and "loop" in k


def test_uncovered_and_missing_target():
    rows = [{"old": "/a", "new": "/gone"}]
    k = kinds(R.check(rows, ["/a", "/b"], ["/c"]))
    assert k == ["missing target", "no redirect"]


def test_home_page_dumping():
    rows = [{"old": f"/p{i}", "new": "/"} for i in range(5)] + [{"old": "/q", "new": "/q2"}]
    assert "home page dumping" in kinds(R.check(rows))


def test_full_urls_are_normalised():
    assert R.norm("https://old.example/Pricing/?ref=x") == "/pricing"
    assert R.norm("/") == "/"


def test_final_map_collapses_chains():
    rows = [{"old": "/a", "new": "/b"}, {"old": "/b", "new": "/c"}]
    assert R.final_map(rows) == {"/a": "/c", "/b": "/c"}


def _in_empty_dir(body):
    import os
    import tempfile
    old = os.getcwd()
    with tempfile.TemporaryDirectory() as tmp:
        os.chdir(tmp)
        try:
            assert not os.path.exists(".crew")
            body(tmp)
        finally:
            os.chdir(old)


def test_runs_with_no_crew_folder_and_reads_profile():
    import contextlib, io, os
    def body(tmp):
        assert R.load_profile(".crew/profile.md") == {}
        with open("map.csv", "w") as fh:
            fh.write("old,new\n/about-us/,/about\n/a,/\n/b,/\n")
        with contextlib.redirect_stdout(io.StringIO()):
            assert R.main(["map.csv"]) == 1, "two of three to home is over the 5 percent default"
        os.makedirs(".crew")
        with open(".crew/website-migration-specialist-agent.md", "w") as fh:
            fh.write("redirect_home_share_max: 70 percent\n")
        with contextlib.redirect_stdout(io.StringIO()):
            assert R.main(["map.csv"]) == 0, "the profile raises the limit to 70 percent"
            assert R.main(["map.csv", "--home-share", "0.1"]) == 1, "the flag wins over the profile"
        assert R._share("0.5") == 0.005 and R._share("5%") == 0.05
    _in_empty_dir(body)


# Query strings. /x?id=1 and /x?id=2 are two old pages, not one page twice.

def run(csv_text, *args, old=None, new=None):
    import contextlib
    import io
    import tempfile
    with tempfile.TemporaryDirectory() as tmp:
        d = pathlib.Path(tmp)
        (d / "map.csv").write_text(csv_text)
        argv = [str(d / "map.csv"), "--profile", str(d / "none.md"), *args]
        for flag, lines in (("--old-urls", old), ("--new-urls", new)):
            if lines is not None:
                (d / flag.strip("-")).write_text("\n".join(lines))
                argv += [flag, str(d / flag.strip("-"))]
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            code = R.main(argv)
        return code, out.getvalue()


def test_two_queries_are_two_sources():
    rows = [{"old": "/item?id=1", "new": "/red"}, {"old": "/item?id=2", "new": "/blue"}]
    assert R.check(rows, ["/item?id=1", "/item?id=2"], ["/red", "/blue"]) == []
    assert R.final_map(rows) == {"/item?id=1": "/red", "/item?id=2": "/blue"}


def test_same_query_twice_is_still_a_duplicate():
    rows = [{"old": "/item?a=1&b=2", "new": "/red"}, {"old": "/item/?b=2&a=1", "new": "/blue"}]
    assert ("duplicate source", "/item?a=1&b=2") in R.check(rows)


def test_query_values_keep_their_case_and_tracking_is_dropped():
    assert R.norm("https://old.example/Item/?id=Ab&utm_source=x&gclid=1#top") == "/item?id=Ab"
    assert R.norm("/?p=12") == "/?p=12" and R.norm("/x?") == "/x"


def test_an_old_query_page_with_no_rule_is_reported():
    rows = [{"old": "/item?id=1", "new": "/red"}]
    assert ("no redirect", "/item?id=2") in R.check(rows, ["/item?id=1", "/item?id=2"], ["/red", "/"])
    assert ("no redirect", "/?p=12") in R.check(rows, ["/?p=12"], ["/red", "/"]), "a new home page does not cover ?p=12"


def test_many_queries_under_one_path_rule_are_reported():
    rows = [{"old": "/item", "new": "/items"}]
    assert R.check(rows, ["/item?id=1"], ["/items"]) == [], "a path rule covers a query"
    assert kinds(R.check(rows, ["/item?id=1", "/item?id=2"], ["/items"])) == ["queries merged"]


def test_chain_and_loop_through_a_path_rule():
    assert "chain" in kinds(R.check([{"old": "/a", "new": "/b?x=1"}, {"old": "/b", "new": "/c"}]))
    assert "loop" in kinds(R.check([{"old": "/a", "new": "/a?x=1"}]))


def test_target_with_a_query_needs_only_its_path():
    assert R.check([{"old": "/find", "new": "/search?q=all"}], (), ["/search"]) == []


QUERY_MAP = "old,new\n/item?id=1,/red\n/item?id=2,/blue\n"


def test_host_that_ignores_queries_is_an_issue():
    code, out = run(QUERY_MAP, "--host", "cloudflare")
    assert code == 1 and "host ignores query" in out and "2 " in out and "Redirect Rule" in out


def test_host_that_can_match_queries_passes_and_says_how():
    for host in ("netlify", "vercel", "apache", "nginx"):
        code, out = run(QUERY_MAP, "--host", host)
        assert code == 0 and host in out and "query" in out, out


def test_no_host_or_an_unknown_host_says_to_test_it():
    for args in ((), ("--host", "other")):
        code, out = run(QUERY_MAP, *args)
        assert code == 0 and "2 rows need a query match" in out and "many redirect files ignore" in out, out


def test_a_map_with_no_query_prints_no_note():
    code, out = run("old,new\n/a,/b\n", "--host", "cloudflare")
    assert code == 0 and out.endswith("\n1 rows, 0 issue(s)\n") and "query" not in out and "note" not in out


def _said(tmp, table, *args, **lists):
    import contextlib
    import io
    t = pathlib.Path(tmp)
    (t / "map.csv").write_text(table, encoding="utf-8")
    args = [str(t / "map.csv"), "--profile", str(t / "none"), *args]
    for name, text in lists.items():
        (t / name).write_text(text, encoding="utf-8")
        args += ["--" + name.replace("_", "-"), str(t / name)]
    out = io.StringIO()
    with contextlib.redirect_stdout(out), contextlib.redirect_stderr(out):
        return R.main(args), out.getvalue()


def test_a_target_on_another_host_is_an_issue():
    import tempfile
    with tempfile.TemporaryDirectory() as tmp:
        table = "old,new\n/pricing-old,https://{}/pricing\n"
        code, said = _said(tmp, table.format("parked.example"), new_urls="https://mysite.example/pricing\n")
        assert code == 1 and "other host" in said and "https://parked.example/pricing" in said, said
        for host in ("mysite.example", "www.mysite.example"):
            assert _said(tmp, table.format(host), new_urls="https://mysite.example/pricing\n")[0] == 0
        code, said = _said(tmp, table.format("parked.example"), new_urls="/pricing\n")
        assert code == 0 and "not checked: if the targets are on your own host" in said, said


def test_nothing_to_check_is_exit_2_and_a_list_not_given_is_named():
    import tempfile
    with tempfile.TemporaryDirectory() as tmp:
        for table, lists in (("old,new\n", {}), ("", {}), ("old,new\n/a,/b\n", {"old_urls": "\n"})):
            code, said = _said(tmp, table, **lists)
            assert code == 2 and "nothing was checked" in said, said
        code, said = _said(tmp, "\ufeffold,new\n/a,/b\n")
        assert code == 0 and "Give --old-urls" in said and "Give --new-urls" in said, said
        assert "not checked" not in _said(tmp, "old,new\n/a,/b\n", old_urls="/a\n", new_urls="/b\n")[1]
        assert "\x1b" not in _said(tmp, "old,new\n/a\x1b[2J,/a\x1b[2J\n")[1]
