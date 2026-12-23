# -*- coding: utf-8 -*-
# Tworzy podstrony artykułów z bloga (osobna strona na artykuł, w każdym języku).
# Uruchom po build_i18n.py: nagłówek, stopka i skrypty są brane z gotowych stron językowych.
import json, os, re, posixpath
BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ARTS = json.load(open(os.path.join(BASE, "_build", "artykuly.json"), encoding="utf-8"))
LANGS = [  # (kod, strona główna, katalog artykułów)
    ("pl", "index.html", "artykuly"),
    ("en", "en/index.html", "en/artykuly"),
    ("uk", "uk/index.html", "uk/artykuly"),
    ("ko", "ko/index.html", "ko/artykuly"),
]
BACK = ["← Wróć do bloga", "← Back to the blog", "← Назад до блогу", "← 블로그로 돌아가기"]
CSS = ("<style>:root{--morze:#4f6b57;--morze-d:#3b5243;--brzoskw:#d9a05b;--mieta:#e8efe9;--krem:#f7f5ef;--ink:#23302a;--terra:#4f6b57;--terra-d:#3b5243;--oliwka:#3b5243;--akcent:#4f6b57;--cta:#4f6b57}"
       "body.art-page header{position:relative;top:auto;background:var(--morze);color:var(--krem)}"
       "body.art-page header.baner{position:relative;top:auto}"
       "body.art-page header.baner .gg{display:flex;height:62px}body.art-page header.baner .kreska{display:block}"
       ".art-s{padding:60px 0 90px}.art-t{max-width:760px;margin:0 auto}"
       ".art-t h1{font-size:clamp(2rem,4vw,3rem);margin:0 0 .6em}"
       ".art-t p{line-height:1.65;margin:0 0 1em}.art-back{margin:0 0 28px}"
       ".art-t .zrodla{font-size:.9rem;opacity:.85;margin-top:2em}</style>")
SKIP = ("http:", "https:", "mailto:", "tel:", "data:")

def rewrite(fragment, page, art_dir):
    def fix(m):
        h = m.group(1)
        if not h or h.startswith(SKIP):
            return m.group(0)
        if h.startswith("#"):
            new = posixpath.relpath(page, art_dir) + h
        else:
            target = posixpath.normpath(posixpath.join(posixpath.dirname(page), h))
            new = posixpath.relpath(target, art_dir)
        return 'href="%s"' % new
    return re.sub(r'href="([^"]*)"', fix, fragment)

def esc(t):
    return t

written = []
for idx, (code, page, art_dir) in enumerate(LANGS):
    built = open(os.path.join(BASE, page), encoding="utf-8").read()
    head = built[built.index("<head>"): built.index("</head>") + len("</head>")]
    header = built[built.index("<header"): built.index("</header>") + len("</header>")]
    footer = built[built.index("<footer"): built.index("</footer>") + len("</footer>")]
    tail = built[built.index("</footer>"):]
    scripts = re.findall(r"<script>(.*?)</script>", tail, flags=re.S)
    keep = []
    for sc in scripts:
        if "PALETY" in sc or "WERSJE" in sc or "pasek" in sc.lower():
            continue
        if "UPAYA_TXT" in sc or "burger" in sc:
            keep.append("<script>" + sc + "</script>")
    assert any("burger" in k for k in keep), "brak skryptu menu"
    os.makedirs(os.path.join(BASE, art_dir), exist_ok=True)
    for a in ARTS:
        out = os.path.join(BASE, art_dir, a["slug"] + ".html")
        title = a["title"][idx]
        h = re.sub(r"<title>.*?</title>", "<title>%s · JogaUpaya</title>" % title, head, flags=re.S)
        h = h.replace("</head>", CSS + "</head>")
        paras = "".join("<p>%s</p>" % p[idx] for p in a["paras"])
        main = ('<main id="gora"><section class="art-s"><div class="w"><div class="art-t">'
                '<p class="art-back"><a class="link" href="%s#blog">%s</a></p>'
                '<h1>%s</h1>%s<p class="zrodla">%s</p>'
                '</div></div></section></main>') % (
                    posixpath.relpath(page, art_dir), BACK[idx], title, paras, a["src"][idx])
        doc = ("<!DOCTYPE html>\n<html lang=\"%s\">\n%s\n<body class=\"art-page\">\n%s\n%s\n%s\n%s\n</body>\n</html>\n"
               % (code, h, rewrite(header, page, art_dir), main, rewrite(footer, page, art_dir), "\n".join(keep)))
        open(out, "w", encoding="utf-8").write(doc)
        written.append(os.path.relpath(out, BASE))
print("\n".join(written))
