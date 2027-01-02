"""Plain-assert tests for contrast.py: known WCAG pairs and the inputs that once gave a false 'all good'."""
import contextlib
import importlib.util
import io
import os
import pathlib
import re
import subprocess
import sys
import tempfile

SKILL = next((pathlib.Path(__file__).resolve().parents[1] / "skills").iterdir())
SPEC = importlib.util.spec_from_file_location("contrast", next((SKILL / "scripts").glob("contrast*.py")))
contrast = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(contrast)


def run(text, *flags, name="t.css", encoding="utf-8"):
    """(exit code, stdout, stderr) of contrast.py on one file, away from any .crew folder."""
    old = os.getcwd()
    with tempfile.TemporaryDirectory() as tmp:
        p = pathlib.Path(tmp) / name
        p.write_bytes(text.encode(encoding))
        flags = [f.replace("{tmp}", tmp) for f in flags]
        first = ["--palette", str(p)] if name == "palette.txt" else [str(p)]
        out, err = io.StringIO(), io.StringIO()
        os.chdir(tmp)
        try:
            with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
                try:
                    code = contrast.main(first + flags)
                except SystemExit as e:
                    code = e.code
        finally:
            os.chdir(old)
    return code, out.getvalue(), err.getvalue()


CSS = """
:root { --surface: #ffffff; --text: #000000; --text-muted: #777777; --icon-subtle: #949494; }
@media (prefers-color-scheme: dark) {
  :root { --surface: #121212; --text: var(--white); --white: #ffffff; --text-muted: #555555; }
}
"""


def test_known_ratios():
    assert round(contrast.ratio((0, 0, 0), (255, 255, 255)), 1) == 21.0
    assert round(contrast.ratio((0x77, 0x77, 0x77), (255, 255, 255)), 2) == 4.48
    assert contrast.parse_colour("#fff") == (255, 255, 255, 1)


def test_colour_spaces():
    def near(v, hexa):
        return all(abs(a - b) <= 1 for a, b in zip(contrast.parse_colour(v)[:3], contrast.parse_colour(hexa)[:3]))
    assert near("oklch(0.9 0 0)", "#dedede") and near("oklch(62.8% 0.2577 29.23)", "#ff0000")
    assert near("oklab(0.452 -0.0325 -0.3115)", "#0000ff") and near("hsl(0 0% 85%)", "#d9d9d9")
    assert near("hsl(210deg, 100%, 50%)", "#0080ff") and near("222.2 47.4% 11.2%", "#0f172a")
    assert near("rgb(100% 0% 0% / 50%)", "#ff0000") and contrast.parse_colour("rgb(100% 0% 0% / 50%)")[3] == .5
    assert near("17 24 39", "#111827")
    for bad in ("", "#12345", "#ggg", "lab(50% 0 0)", "1rem", "rgb(1 2)", "hsl(a b c)"):
        assert contrast.parse_colour(bad) is None, bad


def test_css_themes_roles_and_thresholds():
    table = contrast.roles_from_css(CSS)
    assert set(table) == {"light", "dark"}
    assert "--icon-subtle" in table["light"]["large"]
    assert table["dark"]["text"]["--text"][:3] == (255, 255, 255)
    res = {(t, tn): ok for t, tn, sn, r, need, ok in contrast.check(table)}
    assert res[("light", "--text")] and not res[("light", "--text-muted")]
    assert res[("light", "--icon-subtle")]
    assert not res[("dark", "--text-muted")]


def test_see_through_text_is_laid_on_its_surface():
    code, out, _ = run(":root{--text: rgba(0,0,0,.3); --bg:#fff}")
    assert code == 1 and "FAIL" in out and "2.0" in out or "2.1" in out, out
    code, out, _ = run(":root{--text: #0000004d; --bg:#fff}")
    assert code == 1


def test_see_through_surface_is_laid_on_the_solid_ones():
    code, out, _ = run(":root{--text:#fff; --bg:#000; --surface-tint: rgba(255,255,255,.6)}")
    assert code == 1 and "--surface-tint over --bg" in out
    code, out, _ = run(":root{--text:#fff; --surface-tint: rgba(255,255,255,.6)}")
    assert code == 2


def test_hsl_and_oklch_are_read_and_the_rest_is_named():
    code, out, _ = run(":root{--text:#111;--text-muted:oklch(0.9 0 0);--text-soft:hsl(0 0% 85%);--bg:#fff}")
    assert code == 1 and out.count("FAIL") == 2 and "3 pairs, 2 below" in out
    code, out, _ = run(":root{--text:#111;--text-muted:lab(50% 0 0);--text-x:var(--nowhere);--bg:#fff}")
    assert code == 2 and "NOT CHECKED, 2" in out and "--text-muted: lab(50% 0 0)" in out and "--text-x" in out


def test_dark_theme_inherits_what_it_forgot():
    code, out, _ = run(":root{--text:#111;--bg:#fff} .dark{--bg:#000}")
    assert code == 1 and "| dark | --text (not set in dark) | --bg | 1.1" in out and "FAIL" in out
    code, out, _ = run(":root{--text:#111;--bg:#fff;--card:#fff} .dark{--bg:#000;--text:#fff}")
    assert code == 1 and "--card (not set in dark)" in out


def test_not_dark_is_light_and_a_highlight_is_no_light_theme():
    t = contrast.roles_from_css(":root:not(.dark){--text:#111;--bg:#fff} .highlight{--text:#eee}")
    assert "dark" not in t and t["light"]["text"]["--text"][0] == 17 and ".highlight" in t


def test_the_two_dark_switches_differ():
    code, out, _ = run(":root{--text:#111;--bg:#fff} @media (prefers-color-scheme:dark){:root{--text:#eee;--bg:#000}}"
                       ":root[data-theme='dark']{--text:#fff;--bg:#000}")
    assert code == 2 and "differ" in out


def test_kit_channels_light_dark_and_own_surface():
    code, out, _ = run(":root{--background:0 0% 100%;--foreground:222.2 84% 4.9%;--primary:222.2 47.4% 11.2%;"
                       "--primary-foreground:210 40% 98%;--muted:210 40% 96.1%;--muted-foreground:215.4 16.3% 46.9%}")
    assert "--primary-foreground | --primary |" in out and "--primary-foreground | --background" not in out
    assert "--muted-foreground | --background" in out and "--muted-foreground | --muted |" in out and code == 1, out
    code, out, _ = run(":root{--background:0 0% 100%;--foreground:0 0% 0%} @theme inline{--color-background:hsl(var(--background))}")
    assert code == 0 and "1 pairs, 0 below" in out
    code, out, _ = run(":root{--text:light-dark(#111,#222);--bg:light-dark(#fff,#000)}")
    assert code == 1 and "| light | --text | --bg | 18" in out and "| dark | --text | --bg | 1.3" in out, out


def test_lengths_fonts_and_urls_do_not_break_the_run():
    code, out, _ = run(":root{--text:#111;--bg:#fff;--text-lg:1.125rem;--font-text:Inter, sans-serif;"
                       "--bg-image:url('data:image/svg+xml;utf8,<svg fill=\"{}\">')}")
    assert code == 0 and "1 pairs, 0 below" in out and "--text-lg" in out
    code, out, _ = run(":root{--text:#111;--bg:#fff;--bg-hero:linear-gradient(#fff,#000)}")
    assert code == 2 and "--bg-hero" in out


def test_nothing_read_is_never_a_pass():
    assert run("")[0] == 2 and run(":root{--gap:4px}")[0] == 2
    assert run(":root{--text:#111;--bg:#fff")[0] == 2
    assert run("theme,role,name\nlight,text,a\n", name="t.csv")[0] == 2
    assert "no column called value" in run("theme,role,name\nlight,text,a\n", name="t.csv")[2]
    assert run("[1]", name="t.json")[0] == 2 and run("{", name="t.json")[0] == 2
    code, _, err = run("x", "--palette", "nowhere.txt")
    assert code == 2 and "Traceback" not in err


def test_csv_and_exit_codes():
    head = "theme,role,name,value\n"
    assert run(head + "light,text,body,#222222\nlight,surface,page,#ffffff\n", name="t.csv")[0] == 0
    assert run(head + "light,text,hint,#aaaaaa\nlight,surface,page,#ffffff\n", name="t.csv")[0] == 1
    assert run("﻿" + head + 'light,Text,"a, b","rgb(0, 0, 0)"\nlight,surface,page,#fff\n', name="t.csv")[0] == 0
    assert run(head + "light,text,a,#000\nlight,surface,page,#fff\n", name="t.csv", encoding="utf-16")[0] == 0
    code, out, _ = run(head + "light,body,a,#000\nlight,text,b,#000\nlight,surface,page,#fff\n", name="t.csv")
    assert code == 2 and "role body" in out


def test_suggest_gives_a_colour_that_passes_everywhere():
    code, out, _ = run(":root{--text-muted:#9aa0a6;--bg:#fff;--surface-raised:#f1f3f4}", "--suggest")
    new = re.search(r"-> (#\w{6})", out).group(1)
    assert code == 1 and contrast.ratio(new, "#ffffff") >= 4.5 and contrast.ratio(new, "#f1f3f4") >= 4.5
    code, out, _ = run(":root{--text:#777;--bg:#fff;--surface-deep:#000;--card:#767676}", "--suggest")
    assert "no shade passes" in out


def test_suggest_names_the_forgotten_surface_instead_of_greying_the_text():
    code, out, _ = run(":root{--bg:#fff;--card:#fff;--text:#1c1c1e} .dark{--bg:#000;--text:#f2f2f7}", "--suggest")
    assert code == 1 and "dark: give --card its own value first" in out and "--text: #f2f2f7 ->" not in out


def test_worked_example_and_starter_file():
    doc = (SKILL / "references" / "worked-example.md").read_text()
    m = re.search(r"```css\n(.*?)```.*?```text\n\$ python3 scripts/contrast.py styles.css([^\n]*)\n(.*?)```", doc, re.S)
    if m:
        _, out, _ = run(m.group(1), *m.group(2).split())
        assert out.strip() == m.group(3).strip()
    starter = SKILL / "assets" / "starter-tokens.css"
    if starter.exists():
        assert run(starter.read_text())[0] == 0
        assert run(starter.read_text(), "--pairs", str(starter.with_name("starter-pairs.txt")))[0] == 0


def test_pairs_file_checks_only_the_pairs_and_names_a_missing_one():
    with tempfile.TemporaryDirectory() as tmp:
        p = pathlib.Path(tmp) / "pairs.txt"
        css = ":root{--text:#111;--text-muted:#949494;--bg:#fff;--accent:#0b57d0;--white:#fff}"
        p.write_text("# used on the button\n--white on --accent\ntext-muted on bg large\n")
        code, out, _ = run(css, "--pairs", str(p))
        assert code == 0 and "2 pairs, 0 below" in out, out
        p.write_text("--white on --brand\n--text on --bg\n")
        code, out, _ = run(css, "--pairs", str(p))
        assert code == 2 and "no colour called --brand" in out


def test_palette_reads_or_names_every_line():
    code, out, _ = run("ink #111\nwhite #fff\nmuted #dddddd99\nsoft rgb(200,200,200)\n", "--require", "AA", name="palette.txt")
    assert code == 1 and "muted on white" in out and "soft" in out
    code, out, _ = run("ink #111\nwhite #fff\nodd #12345\nstrange text\n", name="palette.txt")
    assert code == 2 and "odd #12345" in out and "strange text" in out
    code, out, err = run("a #fffa\nb #000\n", "--require", "AA", name="palette.txt")
    assert code == 0 and "Traceback" not in err


def test_palette_pairs_and_two_ways_out():
    text = "white #FFFFFF\nblack #000000\nbutton blue #3B9CFF\n\nwhite on button blue\nblack on white\n"
    code, out, _ = run(text, "--suggest", name="palette.txt")
    assert code == 1 and "1 of 2 pairs fail AA" in out and "button blue #" in out
    new = re.search(r"button blue (#\w{6})", out).group(1)
    assert contrast.ratio("#ffffff", new) >= 4.5
    code, out, _ = run("a #000\nb #fff\na on c\n", name="palette.txt")
    assert code == 2 and "no colour called c" in out


def test_a_near_miss_is_not_shown_as_the_limit():
    assert contrast.show(4.4996, 4.5) == "4.49" and contrast.show(2.64, 4.5) == "2.64"


def test_scripts_run_with_no_crew_folder():
    scripts = sorted(SKILL.glob("scripts/*.py"))
    assert scripts
    with tempfile.TemporaryDirectory() as tmp:
        for s in scripts:
            r = subprocess.run([sys.executable, "-I", str(s), "--help"], capture_output=True, text=True, cwd=tmp, timeout=60)
            assert r.returncode == 0, (s.name, r.stderr)
        assert not os.path.exists(os.path.join(tmp, ".crew"))


def test_the_background_of_an_icon_or_label_is_a_surface():
    assert [contrast.role_of(n) for n in ("--icon-bg", "--label-background", "--text-selection-bg")] == ["surface"] * 3
    assert [contrast.role_of(n) for n in ("--on-background", "--text-on-bg", "--bg-text", "--background-foreground")] == ["text"] * 4
    code, out, _ = run(":root{--bg:#fff;--text:#111;--icon-bg:#eee}")
    assert code == 0 and "--text | --icon-bg" in out, out


def test_every_css_colour_name_is_read():
    assert contrast.parse_colour("Tomato")[:3] == (255, 99, 71) and contrast.parse_colour("rebeccapurple")[:3] == (102, 51, 153)
    assert contrast.parse_colour("currentColor") is None and contrast.parse_colour("tomatoes") is None
