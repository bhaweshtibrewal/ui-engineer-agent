"""A saved answer never beats what was typed, also when the option is shortened (--min for --min-days)."""
import importlib.util
import pathlib
import tempfile

ROOT = pathlib.Path(__file__).resolve().parents[1]


def test_a_shortened_option_beats_the_saved_answer():
    for name in ['skills/ui-engineer-agent/scripts/contrast.py']:
        spec = importlib.util.spec_from_file_location("with_saved_answers", ROOT / name)
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        for key, flag in mod.CREW_KEYS.items():
            flag, sub = (flag, None) if isinstance(flag, str) else flag
            first = [] if not sub else [sub if isinstance(sub, str) else sub[0]]
            with tempfile.TemporaryDirectory() as tmp:
                saved = pathlib.Path(tmp, "profile.md")
                saved.write_text(f"{key}: saved\n", encoding="utf-8")
                run = lambda *typed: [str(x) for x in mod._with_crew_profile([*first, *typed, "--profile", str(saved)])]
                assert run()[-2:] == [flag, "saved"], (name, key)
                for typed in ([flag[:-1], "typed"], [flag[:-1] + "=typed"], [flag, "typed"]):
                    assert "saved" not in run(*typed), (name, key, typed)
