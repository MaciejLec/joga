# -*- coding: utf-8 -*-
# Flagi jako wbudowane SVG (prostokąty). Używane przez build_i18n.py.

def _trigram(cx, cy, angle, pattern):
    # pattern: lista 3 pozycji od góry: "s" (ciągła) lub "b" (przerwana)
    out = []
    for i, kind in enumerate(pattern):
        dy = (i - 1) * 2.1
        y = cy + dy
        if kind == "s":
            out.append(f'<rect x="{cx-3.2:.2f}" y="{y-0.45:.2f}" width="6.4" height="0.9"/>')
        else:
            out.append(f'<rect x="{cx-3.2:.2f}" y="{y-0.45:.2f}" width="2.7" height="0.9"/>'
                       f'<rect x="{cx+0.5:.2f}" y="{y-0.45:.2f}" width="2.7" height="0.9"/>')
    return f'<g transform="rotate({angle} {cx} {cy})">' + "".join(out) + "</g>"

_KR_TRIGRAMS = (
    _trigram(7.6, 5.6, -33.7, "sss") +   # ☰
    _trigram(22.4, 5.6, 33.7, "bsb") +   # ☵
    _trigram(7.6, 14.4, 33.7, "bbb") +   # ☷
    _trigram(22.4, 14.4, -33.7, "sbs")   # ☲
)

FLAG_SVG = {
    # Polska: 8:5
    "pl": ('<img class="flag" src="data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAACAAAAAUCAIAAABj86gYAAAAJUlEQVR42mP4T2PAMGrBqAWjFtDBgjsiNjRFoxaMWjBqAR0sAACagTOMy10HNwAAAABJRU5ErkJggg==" alt="" aria-hidden="true" width="16" height="10">'),  # PNG (obraz nie jest odwracany przez Smart Invert)
    # Ukraina: 3:2
    "uk": ('<svg class="flag" viewBox="0 0 30 20" role="img" aria-hidden="true">'
           '<rect width="30" height="10" fill="#005bbb"/><rect y="10" width="30" height="10" fill="#ffd500"/></svg>'),
    # Wielka Brytania (Union Jack): 2:1
    "en": ('<svg class="flag" viewBox="0 0 60 30" role="img" aria-hidden="true">'
           '<clipPath id="fl-s"><path d="M0,0v30h60v-30z"/></clipPath>'
           '<clipPath id="fl-t"><path d="M30,15h30v15zv15h-30zh-30v-15zv-15h30z"/></clipPath>'
           '<rect width="60" height="30" fill="#012169"/>'
           '<g clip-path="url(#fl-s)"><path d="M0,0 60,30M60,0 0,30" stroke="#fff" stroke-width="6"/>'
           '<path d="M0,0 60,30M60,0 0,30" clip-path="url(#fl-t)" stroke="#c8102e" stroke-width="4"/></g>'
           '<path d="M30,0v30M0,15h60" stroke="#fff" stroke-width="10"/>'
           '<path d="M30,0v30M0,15h60" stroke="#c8102e" stroke-width="6"/></svg>'),
    # Korea Południowa: 3:2
    "ko": ('<svg class="flag" viewBox="0 0 30 20" role="img" aria-hidden="true">'
           '<rect width="30" height="20" fill="#ffffff"/>'
           '<circle cx="15" cy="10" r="5" fill="#0047a0"/>'
           '<path d="M10,10a5,5 0 0 1 10,0z" fill="#cd2e3a"/>'
           + _KR_TRIGRAMS +
           '</svg>'),
}
