import importlib.util
import pathlib

P = pathlib.Path(__file__).resolve().parents[1] / "skills/embeddable-tool-engineer-agent/scripts/embed_lint.py"
spec = importlib.util.spec_from_file_location("embed_lint", P)
el = importlib.util.module_from_spec(spec)
spec.loader.exec_module(el)


def test_clean_tool_passes():
    js = ("const HOST='https://h.example';\nparent.postMessage({h:1}, HOST);\n"
          "addEventListener('message', e => { if (e.origin !== HOST) return; });\n")
    assert el.lint_text("tool.js", js) == []


def test_wildcard_origin_and_document_height():
    js = "parent.postMessage({h: document.documentElement.scrollHeight}, '*');\n"
    probs = el.lint_text("tool.js", js)
    assert len(probs) == 2


def test_listener_without_origin_check():
    assert any("origin check" in p for p in el.lint_text("a.js", "addEventListener('message', e => go(e.data));"))


def test_small_input_font_and_viewport():
    html = "<html><head><style>input{font-size:14px}</style></head><body></body></html>"
    probs = el.lint_text("index.html", html)
    assert any("under 16px" in p for p in probs) and any("viewport" in p for p in probs)


def test_secret_in_browser_code():
    key = "sk-" + "a" * 20
    assert any("secret" in p for p in el.lint_text("a.js", f"const k = '{key}';"))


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


def test_runs_with_no_crew_folder():
    import contextlib, io
    def body(tmp):
        with open("tool.js", "w") as fh:
            fh.write("const HOST='https://h.example';\nparent.postMessage({h:1}, HOST);\n"
                     "addEventListener('message', e => { if (e.origin !== HOST) return; });\n")
        with contextlib.redirect_stdout(io.StringIO()):
            assert el.main(["tool.js"]) == 0
    _in_empty_dir(body)
