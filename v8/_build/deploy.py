"""Wersja do wysłania na serwer: strony HTML bez wklejonych zdjęć (base64).

Zdjęcia z img/ wracają do plików w dist/img/ i są ładowane przez przeglądarkę
osobno (cache, leniwe ładowanie). Strony nie zmieniają się poza ścieżkami obrazów.

Uruchom: cd v8/_build && python3 -I deploy.py   (po build_i18n.py i build_artykuly.py)
"""
import base64, os, re, shutil, sys

V8 = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # .../v8
BASE = os.path.dirname(V8)                                       # katalog główny repozytorium
IMG = BASE + "/img"
DIST = BASE + "/dist"

# mapa: zawartość base64 -> nazwa pliku w img/
by_b64 = {}
for name in os.listdir(IMG):
    if name.rsplit(".", 1)[-1].lower() in ("jpg", "jpeg", "png", "svg", "webp"):
        with open(os.path.join(IMG, name), "rb") as f:
            by_b64.setdefault(base64.b64encode(f.read()).decode(), name)

DATA_RE = re.compile(r"data:image/[a-z+]+;base64,([A-Za-z0-9+/=]+)")

def page_files():
    out = [os.path.join(V8, "index.html")]
    for d in ("en", "uk", "ko", "artykuly"):
        for root, _, files in os.walk(os.path.join(V8, d)):
            out += [os.path.join(root, f) for f in files if f.endswith(".html")]
    return out

if os.path.exists(DIST):
    shutil.rmtree(DIST)
os.makedirs(DIST + "/img")
used = set()
total_in = total_out = 0
for src in page_files():
    rel = os.path.relpath(src, V8)
    dst = os.path.join(DIST, rel)
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    text = open(src, encoding="utf-8").read()
    total_in += len(text.encode("utf-8"))
    depth = rel.count(os.sep)              # 0 = strona główna, 1 = en/ lub artykuly/, 2 = en/artykuly/
    prefix = "../" * depth + "img/"
    def repl(m):
        name = by_b64.get(m.group(1))
        if name is None:
            return m.group(0)              # np. wygenerowana flaga: zostaje w HTML
        used.add(name)
        return prefix + name
    text = DATA_RE.sub(repl, text)
    total_out += len(text.encode("utf-8"))
    open(dst, "w", encoding="utf-8").write(text)

for name in sorted(used):
    shutil.copy2(os.path.join(IMG, name), os.path.join(DIST, "img", name))

# plik papieru używany w CSS (url("../img/papier.png") w szablonie)
papier = os.path.join(IMG, "papier.png")
print("strony:", len(page_files()), "| HTML przed:", round(total_in/1e6,2), "MB, po:", round(total_out/1e6,2), "MB")
print("obrazy w dist/img:", len(used), "plików,", round(sum(os.path.getsize(os.path.join(DIST,"img",n)) for n in used)/1e6,2), "MB")
print("suma dist:", round(sum(os.path.getsize(os.path.join(r,f)) for r,_,fs in os.walk(DIST) for f in fs)/1e6,2), "MB")

# SEO: canonical, hreflang (wersje językowe) i Open Graph – osobno dla każdej strony
SITE = "https://maciejlec.github.io/joga/"
LANG_DIR = {"pl": "", "en": "en/", "uk": "uk/", "ko": "ko/"}
def page_info(rel):
    """Zwraca (język, nazwa pliku artykułu albo None) dla ścieżki względnej w dist."""
    for lang in ("en", "uk", "ko"):
        if rel.startswith(LANG_DIR[lang]):
            rest = rel[len(LANG_DIR[lang]):]
            return lang, (rest[len("artykuly/"):] if rest.startswith("artykuly/") else None) if rest != "index.html" else None
    if rel.startswith("artykuly/"):
        return "pl", rel[len("artykuly/"):]
    return "pl", None
def page_url(lang, slug):
    if slug is None:
        return SITE + LANG_DIR[lang]
    return SITE + LANG_DIR[lang] + "artykuly/" + slug
seo_pages = []
for root, _, files in os.walk(DIST):
    for f in files:
        if f.endswith(".html"):
            rel = os.path.relpath(os.path.join(root, f), DIST).replace(os.sep, "/")
            seo_pages.append(rel)
for rel in seo_pages:
    path = os.path.join(DIST, rel)
    h = open(path, encoding="utf-8").read()
    if 'rel="canonical"' in h or "</head>" not in h:
        continue
    lang, slug = page_info(rel)
    alts = []
    for l in ("pl", "en", "uk", "ko"):
        target = os.path.join(DIST, LANG_DIR[l] + ("artykuly/" + slug if slug else "index.html")) if slug else os.path.join(DIST, LANG_DIR[l] + "index.html")
        if os.path.exists(target):
            alts.append('<link rel="alternate" hreflang="%s" href="%s">' % (l, page_url(l, slug)))
    if alts:
        alts.append('<link rel="alternate" hreflang="x-default" href="%s">' % page_url("pl", slug))
    url = page_url(lang, slug)
    t = re.search(r"<title>(.*?)</title>", h, re.S)
    d = re.search(r'<meta name="description" content="([^"]*)"', h)
    title = t.group(1) if t else "JogaUpaya"
    desc = d.group(1) if d else ""
    og = ['<link rel="canonical" href="%s">' % url] + alts + [
        '<meta property="og:type" content="website">',
        '<meta property="og:site_name" content="JogaUpaya">',
        '<meta property="og:locale" content="%s">' % {"pl": "pl_PL", "en": "en_US", "uk": "uk_UA", "ko": "ko_KR"}[lang],
        '<meta property="og:url" content="%s">' % url,
        '<meta property="og:title" content="%s">' % title,
        '<meta property="og:description" content="%s">' % desc,
        '<meta property="og:image" content="%simg/grupa-hero.jpg">' % SITE,
    ]
    h = h.replace("</head>", "\n".join(og) + "\n</head>", 1)
    open(path, "w", encoding="utf-8").write(h)
print("seo: strony", len(seo_pages))

# mapa strony i robots.txt (adres strony na GitHub Pages)
SITE = "https://maciejlec.github.io/joga/"
urls = []
for root, _, files in os.walk(DIST):
    for f in files:
        if f.endswith(".html"):
            rel = os.path.relpath(os.path.join(root, f), DIST).replace(os.sep, "/")
            urls.append(SITE + ("" if rel == "index.html" else rel[:-len("index.html")] if rel.endswith("/index.html") else rel))
urls = sorted(set(urls))
xml = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
xml += ["  <url><loc>%s</loc></url>" % u for u in urls]
xml.append("</urlset>")
open(os.path.join(DIST, "sitemap.xml"), "w", encoding="utf-8").write("\n".join(xml) + "\n")
open(os.path.join(DIST, "robots.txt"), "w", encoding="utf-8").write(
    "User-agent: *\nAllow: /\n\nSitemap: " + SITE + "sitemap.xml\n")
print("sitemap:", len(urls), "adresów")
