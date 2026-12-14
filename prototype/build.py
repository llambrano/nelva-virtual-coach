"""Build the clickable prototype pages from the design canvas source files.

    python3 prototype/build.py

Reads design/desktop.dc.html and design/mobile.dc.html and writes desktop.html and
mobile.html at the repo root (served by GitHub Pages). Re-run after updating the design files.
"""
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parent.parent
BOARDS = [
    ("desktop", "Virtual Coach — desktop prototype", 1100),
    ("mobile", "Virtual Coach — mobile prototype", 390),
]

# The canvas positions lightboxes inside one tall board. In a real window they are pinned
# to the top of the screen instead (production spec: position: fixed; top: 24px), just
# below the prototype bar, whose height is kept in --bar.
FIXED_CSS = {
    "desktop": """
#board [role=dialog]{position:fixed!important;inset:var(--bar,40px) 0 0 0!important;padding-top:24px!important;overflow-y:auto}
""",
    "mobile": """
#board [role=dialog]{position:fixed!important;top:var(--bar,40px)!important;bottom:0!important;height:auto!important;
  left:max(0px,calc(50% - 195px))!important;right:auto!important;width:min(100%,390px)!important}
""",
}

PAGE = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
{helmet}
<style>
html,body{{margin:0;background:#E9EFED}}
body{{padding-top:var(--bar,40px)}}
.proto-bar{{position:fixed;top:0;left:0;right:0;z-index:50;display:flex;gap:16px;align-items:center;justify-content:space-between;
  padding:10px 20px;background:#123F43;color:#fff;font:600 14px 'Source Sans 3',system-ui,sans-serif}}
.proto-bar a{{color:#9FDCC3;text-decoration:none;margin-left:16px}}
.proto-bar a:hover{{color:#fff}}
.proto-bar a[aria-current]{{color:#fff;text-decoration:underline;text-underline-offset:3px}}
.proto-note{{font-weight:400;color:#C9DCD9}}
.proto-board{{width:{width}px;margin:0 auto;box-shadow:0 0 0 1px #DCE6E4}}
@media (max-width:{width}px){{.proto-board{{margin:0}}}}
@media (max-width:700px){{.proto-note{{display:none}}}}
{fixed_css}</style>
</head>
<body>
<div class="proto-bar">
  <span>Nelva Virtual Coach redesign <span class="proto-note">· prototype with made-up patients, "today" is 11/13/2026</span></span>
  <nav><a href="./"{cur_home}>Start</a><a href="desktop.html"{cur_desktop}>Desktop</a><a href="mobile.html"{cur_mobile}>Mobile</a></nav>
</div>
<div class="proto-board" id="board"></div>
<script type="text/x-template" id="tpl">
{template}
</script>
<script src="prototype/runtime.js"></script>
<script>
{script}
(function () {{
  var bar = document.querySelector('.proto-bar');
  var setBar = function () {{ document.documentElement.style.setProperty('--bar', bar.offsetHeight + 'px'); }};
  setBar(); window.addEventListener('resize', setBar);
}})();
mountBoard(Component, document.getElementById('tpl'), document.getElementById('board'));
</script>
</body>
</html>
"""


def build(name, title, width):
    src = (ROOT / "design" / f"{name}.dc.html").read_text(encoding="utf-8")
    body = re.search(r"<x-dc>(.*)</x-dc>", src, re.S).group(1)
    helmet = re.search(r"<helmet>(.*?)</helmet>", body, re.S).group(1).strip()
    template = re.sub(r"<helmet>.*?</helmet>", "", body, flags=re.S).strip()
    script = re.search(r'<script type="text/x-dc"[^>]*>(.*?)</script>', src, re.S).group(1).strip()
    if "</script" in template:
        raise SystemExit(f"{name}: template contains a script tag")
    cur = {k: (' aria-current="page"' if k == name else "") for k in ("home", "desktop", "mobile")}
    html = PAGE.format(fixed_css=FIXED_CSS[name].strip() + "\n", title=title, helmet=helmet, width=width, template=template, script=script,
                       cur_home=cur["home"], cur_desktop=cur["desktop"], cur_mobile=cur["mobile"])
    (ROOT / f"{name}.html").write_text(html, encoding="utf-8")
    print("wrote", f"{name}.html")


for b in BOARDS:
    build(*b)
