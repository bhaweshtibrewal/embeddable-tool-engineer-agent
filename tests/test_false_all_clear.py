"""Hard inputs that once gave a false "0 problem(s)"."""
import contextlib
import importlib.util
import io
import pathlib
import tempfile

P = pathlib.Path(__file__).resolve().parents[1] / "skills/embeddable-tool-engineer-agent/scripts/embed_lint.py"
spec = importlib.util.spec_from_file_location("embed_lint", P)
el = importlib.util.module_from_spec(spec)
spec.loader.exec_module(el)


def run(files, *args):
    with tempfile.TemporaryDirectory() as d:
        for name, body in files.items():
            p = pathlib.Path(d, name)
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_bytes(body if isinstance(body, bytes) else body.encode("utf-8"))
        out = io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(out):
            code = el.main([a.replace("@", d + "/") for a in args])
        return code, out.getvalue()


BAD = "parent.postMessage(x, '*');\n"


def test_nothing_read_is_exit_2():
    for files, args in (({}, ("@gone",)), ({"a.js": BAD}, ("@a.js", "@gone.js")), ({"a.txt": "x"}, ("@",)), ({"a.txt": BAD}, ("@a.txt",)),
                        ({"node_modules/a.js": BAD}, ("@",))):
        code, text = run(files, *args)
        assert code == 2 and "nothing was checked" in text, (args, code, text)


def test_files_that_were_skipped():
    for name in ("A.JS", "embed.mjs"):
        assert run({name: BAD}, "@")[0] == 1, name
    code, text = run({"node_modules/tool/a.js": BAD.encode("utf-16")}, "@node_modules/tool")
    assert code == 1 and "1 file(s) read" in text, text


def test_message_to_any_origin_in_every_layout():
    for js in ("parent.postMessage(JSON.stringify(x), '*')", "parent.postMessage({\n  a: f(1),\n}, \"*\");", "w.postMessage(x, `*`)",
               "w.postMessage(x, { targetOrigin: '*' })", "w.postMessage(x, '*', [port])"):
        assert any("any origin" in p for p in el.lint_text("a.js", js)), js
    assert el.lint_text("a.js", "w.postMessage({ a: '*' , b: 1 }, HOST)") == []


def test_own_origin_is_no_check_of_the_sender():
    listen = "addEventListener('message', e => go(e.data));"
    assert any("origin check" in p for p in el.lint_text("a.js", "const me = location.origin;\n" + listen))
    assert any("origin check" in p for p in el.lint_text("a.js", "window.onmessage = e => go(e.data);"))
    for ok in ("addEventListener('message', ({ data, origin }) => { if (origin !== HOST) return; });",
               "addEventListener('message', e => { if (e.origin !== location.origin) return; });",
               "addEventListener('message', e => { const { origin } = e; if (origin !== HOST) return; });"):
        assert el.lint_text("a.js", ok) == [], ok


def test_small_fonts_in_other_units():
    for css in ("input { font-size: 15.5px }", "input { font-size: .8rem }", "<input style={{ fontSize: 14 }} />", "s = { fontSize: '0.9rem' }"):
        assert any("under 16px" in p for p in el.lint_text("a.jsx", css)), css
    for css in ("input { font-size: 16px }", "input { font-size: 1rem }", "s = { fontSize: 160 }", "s = { fontSize: size }"):
        assert el.lint_text("a.jsx", css) == [], css


def test_keys_in_other_spellings():
    long = "a1" * 12
    for js in (f"const apiKey = '{long}'", f"API_KEY: \"{long}\"", f"'apiKey': `{long}`", "k = '" + "sk-" + "proj-" + long + "'"):
        assert any("secret" in p for p in el.lint_text("a.js", js)), js
    assert el.lint_text("a.js", "class='task-" + "b" * 20 + "'") == []
