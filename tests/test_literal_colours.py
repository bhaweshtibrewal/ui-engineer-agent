"""literal_colours.py: planted offenders fire, allowed patterns stay quiet, nothing read is never a pass."""
import pathlib
import subprocess
import sys
import tempfile

SKILL = pathlib.Path(__file__).resolve().parents[1] / "skills" / "ui-engineer-agent"
TOKENS = ":root{--bg:#fff;--text:#111;--text-muted:#6b7280;--accent:#1d4ed8}"


def run(files, *flags, tokens=TOKENS):
    with tempfile.TemporaryDirectory() as tmp:
        d = pathlib.Path(tmp)
        (d / "tokens.css").write_text(tokens)
        (d / "src").mkdir()
        for name, body in files.items():
            data = body if isinstance(body, bytes) else body.encode()
            (d / "src" / name).write_bytes(data)
        r = subprocess.run([sys.executable, "-I", str(SKILL / "scripts/literal_colours.py"), "src", "--tokens", "tokens.css", *flags],
                           capture_output=True, text=True, cwd=d, timeout=15)
        assert "Traceback" not in r.stderr, r.stderr
        return r.returncode, r.stdout + r.stderr


def test_planted_offenders_fire():
    bad = {
        "a.css": ".x{color:#111} .y{background:rgb(1, 2, 3)} .z{border:1px solid red}\n.q{color: hsl(0 0% 50%)}",
        "b.tsx": '<p style={{color:"#6b7280"}} className="bg-[#FFF] text-red-500 border-white" />',
        "c.vue": '<template><p fill="#abc"/></template>\n<style>\n.a { color: navy; }\n</style>',
        "d.js": "const line = `1px solid #1d4ed8`; const g = 'linear-gradient(90deg, #000, oklch(0.5 0.1 20))'",
    }
    code, out = run(bad)
    assert code == 1
    for x in ("| #111 (as text) | 1 | --text (same)", "rgb(1, 2, 3)", "| red |", "hsl(0 0% 50%)", "#6b7280 (as text) | 1 | --text-muted (same)",
              "#fff (as background) | 1 | --bg (same)", "text-red-500", "border-white", "#abc", "navy", "| #1d4ed8 | 1 | --accent (same)", "#000", "oklch(0.5 0.1 20)"):
        assert x in out, (x, out)
    assert "13 colours outside the tokens in 4 of 4 files" in out, out


def test_allowed_patterns_stay_quiet():
    good = {
        "a.css": "#fade { color: var(--text) } /* was #fff */ .b{background:url(data:image/svg+xml,%23fff#fff)} .red{gap:4px}\n.c{color:rgb(var(--x) / 50%)}",
        "b.tsx": "// ticket #1234, once #fff\n<a href=\"#add\" id='#abc'>Order #4821 is ready, see #cafe</a>\nconst q = document.querySelector('#bad')",
        "c.html": '<svg><use href="#ace"/></svg><p>Red shoes &#123;</p>',
        "d.tsx": '<b fill="#ea4335" /> {/* colour-ok: another company\'s mark */}',
    }
    code, out = run(good)
    assert code == 0 and "0 colours outside the tokens in 0 of 4 files read, 1 allowed" in out, out


def test_limit_only_goes_down():
    f = {"a.css": ".x{color:#111}\n.y{color:#111}"}
    assert run(f, "--max", "2")[0] == 0 and run(f, "--max", "1")[0] == 1


def test_wrong_kind_of_token_is_not_proposed():
    code, out = run({"a.css": ".x{color:#fff}"})
    assert "no text token. --bg has this colour" in out


def test_nothing_read_is_never_a_pass():
    assert run({})[0] == 2 and run({"a.txt": "#fff"})[0] == 2
    assert run({"a.css": ""})[0] == 0
    assert run({"a.css": ".a{}"}, tokens="")[0] == 2
    code, out = run({"a.css": ".a{}", "b.css": b"\xff\xff\x00\x81"})
    assert code == 2 and "NOT READ" in out
    r = subprocess.run([sys.executable, "-I", str(SKILL / "scripts/literal_colours.py"), "nowhere"], capture_output=True, text=True)
    assert r.returncode == 2 and "no such file" in r.stderr


def test_worked_example_is_what_the_scripts_print():
    doc = (SKILL / "references/worked-example.md").read_text()
    for cmd in (["literal_colours.py", "scripts/sample-app", "--tokens", "scripts/sample-app/tokens.css"],
                ["contrast.py", "scripts/sample-app/tokens.css", "--only-fail", "--suggest"]):
        r = subprocess.run([sys.executable, "-I", str(SKILL / "scripts" / cmd[0]), *cmd[1:]], capture_output=True, text=True, cwd=SKILL)
        assert r.returncode == 1 and r.stdout.strip() in doc, r.stdout


def test_a_value_over_several_lines_is_read():
    code, out = run({"a.css": ".a{\n  background: linear-gradient(\n    #ff0000 0%,\n    navy 100%\n  );\n  box-shadow:\n    0 1px 2px #abcdef;\n}"})
    assert "#ff0000" in out and "| navy |" in out and "#abcdef" in out and "3 colours" in out, out


def test_an_id_selector_is_no_colour():
    code, out = run({"a.css": "a:hover #fade { gap: 0 }\na:hover,\n#bad,\n#add:focus #ace { gap: 0 }\n.x { &:hover #cab { gap: 0 } }"})
    assert code == 0, out


def test_commented_out_code_in_scss_is_no_colour():
    code, out = run({"b.scss": "// color: #abcdef;\n.b { gap: 0 } // once: red\n.c { background: url(//cdn.example/x.png) #123456 }"})
    assert "1 colours" in out and "#123456" in out, out


def test_names_that_end_in_id_or_to_are_not_ids():
    code, out = run({"c.tsx": 'const solid = "#123456"; const photo = "#654321";\n<i id="#abc" data-to="#abc" />'})
    assert "2 colours" in out and "#123456" in out and "#654321" in out, out


def test_every_css_colour_name_is_found_but_not_in_a_font_name():
    code, out = run({"a.css": ".t{color: tomato;border:1px solid lightgray;background:RebeccaPurple}\n.u{font-family: Red Hat Display;animation: snow 3s;grid-area: gold;content:\"Red\"}"})
    assert "3 colours" in out and "tomato" in out and "lightgray" in out and "rebeccapurple" in out, out


def test_palette_classes_for_one_side():
    code, out = run({"c.tsx": '<i className="border-t-red-500 border-x-white divide-y-gray-200 ring-offset-white border-t-2" />'})
    assert all(x in out for x in ("border-t-red-500", "border-x-white", "ring-offset-white")) and "border-t-2" not in out, out


def test_one_long_minified_line_is_read_in_time():
    css = "".join(f".c{i}{{color:#{i:03x};background:linear-gradient(#fff,#{i:03x});border:1px solid red}}" for i in range(4000))
    code, out = run({"a.css": css + "a:hover #fade{gap:0}"})  # run() gives up after 15 seconds
    assert code == 1 and "| red | 4000 |" in out and "16000 colours" in out, out[-300:]


def test_one_long_list_of_colours_is_read_in_time():
    for name, body in (("a.css", ".a{--x:" + "#fff " * 30000 + "}"), ("b.css", ".a{--x:" + "#fff," * 30000 + "}"), ("c.js", 'x="solid ' + "#fff," * 30000 + '"')):
        code, out = run({name: body})
        assert code == 1 and "30000 colours" in out, (name, out[-300:])
