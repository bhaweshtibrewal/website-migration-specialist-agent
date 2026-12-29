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
