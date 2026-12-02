import json, re, sys, os
sys.path.insert(0, os.path.dirname(__file__))
from house import house, ROOMS

B = os.path.dirname(os.path.abspath(__file__))
SITE = sys.argv[1] if len(sys.argv) > 1 else "https://a2qservices.vercel.app"
OUT = sys.argv[2] if len(sys.argv) > 2 else os.path.join(B, "..", "repo", "index.html")

a, q, two, xa, W = open(f"{B}/mark_parts.txt").read().split("\n")
xa = float(xa); W = float(W)
word, WW = open(f"{B}/word.txt").read().split("\n")
MARK_W = f"{W:.1f}"; WORD_W = f"{float(WW):.1f}"
tile = f'<rect x="{xa+2:.2f}" y="10" width="19" height="25" rx="2.5"'
LOGO = (
    f'<symbol id="a2q-mark" viewBox="0 0 {MARK_W} 68"><path fill="currentColor" d="{a}{q}"/>'
    f'{tile} fill="#F25B3A"/><path fill="#1E1410" d="{two}"/></symbol>'
    f'<symbol id="a2q-mark-solid" viewBox="0 0 {MARK_W} 68"><path fill="#1E1410" d="{a}{q}"/>'
    f'{tile} fill="#1E1410"/><path fill="#F25B3A" d="{two}"/></symbol>'
    f'<symbol id="a2q-word" viewBox="0 0 {WORD_W} 13"><path fill="currentColor" d="{word}"/></symbol>'
)

def lit(svg, keys):
    for k in keys:
        svg = svg.replace(f'class="rm" data-k="{k}"', f'class="rm on" data-k="{k}"')
    return svg

all_keys = [r[0] for r in ROOMS]
CROP_K = lit(house("panel", "284 294 196 150"), ["kitchen"])
CROP_B = lit(house("panel", "322 150 156 156"), ["bathroom"])
CROP_W = lit(house("panel", "0 40 620 490"), all_keys)

buttons = "".join(
    f'<button class="key" type="button" aria-pressed="false" data-k="{k}"><span class="kl" aria-hidden="true">{L}</span><span class="kn">{n}</span></button>'
    for k, L, n, b, _ in ROOMS)
options = "".join(f'<option>{n}</option>' for k, L, n, b, _ in ROOMS if k != "queens")
rooms_json = json.dumps([{"k": k, "l": L, "n": n, "b": b} for k, L, n, b, _ in ROOMS], ensure_ascii=False)

FAQ = [
    ("Are you licensed and insured?", "Yes. A2Q Services is a licensed and insured general contractor."),
    ("What areas do you serve?", "Queens, New York. If your home is in Queens, it’s in our service area."),
    ("Is the quote free?", "Yes. Ask any question or start a free quote by phone, by email or with the form on this page."),
    ("What kind of work do you take on?", "Kitchens, baths, repairs, custom builds and more: attics, basements, laundry rooms, windows and doors, whole-house renovations, HVAC, paint, flooring, garages, exterior and roofing, yards and decks, and home additions."),
    ("How do I get started?", "Call (347) 292-9452, email info@a2qservices.com, or send the form with the room you’re thinking about."),
]
faq_html = "".join(f'<details><summary>{qq}</summary><p class="a">{aa}</p></details>' for qq, aa in FAQ)

services = [n for k, L, n, b, _ in ROOMS if k != "queens"]
graph = {
    "@context": "https://schema.org",
    "@graph": [
        {"@type": "WebSite", "@id": f"{SITE}/#website", "url": f"{SITE}/", "name": "A2Q Services", "inLanguage": "en-US",
         "publisher": {"@id": f"{SITE}/#business"}},
        {"@type": "WebPage", "@id": f"{SITE}/#webpage", "url": f"{SITE}/",
         "name": "A2Q Services | Licensed General Contractor in Queens, NY",
         "description": "Licensed and insured remodeling for Queens homes: kitchens, baths, repairs, custom builds and every room from attic to basement. Free quotes.",
         "isPartOf": {"@id": f"{SITE}/#website"}, "about": {"@id": f"{SITE}/#business"},
         "primaryImageOfPage": {"@id": f"{SITE}/#ogimage"}, "video": {"@id": f"{SITE}/#ogvideo"}, "inLanguage": "en-US"},
        {"@type": "ImageObject", "@id": f"{SITE}/#ogimage", "url": f"{SITE}/og/og-image.jpg", "contentUrl": f"{SITE}/og/og-image.jpg",
         "width": 1200, "height": 630, "caption": "A2Q Services: every room, from attic to Queens."},
        {"@type": "VideoObject", "@id": f"{SITE}/#ogvideo", "name": "A2Q Services: every room, from attic to Queens",
         "description": "A section drawing of a Queens house draws itself and every room A2Q works on is labeled A to Y, ending on Q for Queens.",
         "thumbnailUrl": f"{SITE}/og/og-image.jpg", "contentUrl": f"{SITE}/og/og-video.mp4", "uploadDate": "2026-12-01",
         "duration": "PT8S", "width": 1200, "height": 630},
        {"@type": "GeneralContractor", "@id": f"{SITE}/#business", "name": "A2Q Services", "url": f"{SITE}/",
         "telephone": "+1-347-292-9452", "email": "info@a2qservices.com", "logo": f"{SITE}/icon-512.png", "image": f"{SITE}/og/og-image.jpg",
         "description": "Licensed and insured general contractor for construction and remodeling in Queens, NY.",
         "areaServed": {"@type": "AdministrativeArea", "name": "Queens, New York"},
         "slogan": "Every room, from attic to Queens.",
         "hasOfferCatalog": {"@type": "OfferCatalog", "name": "Construction and remodeling services",
                             "itemListElement": [{"@type": "Offer", "itemOffered": {"@type": "Service", "name": s, "areaServed": "Queens, NY"}} for s in services]}},
        {"@type": "FAQPage", "@id": f"{SITE}/#faq", "mainEntity": [
            {"@type": "Question", "name": qq, "acceptedAnswer": {"@type": "Answer", "text": aa}} for qq, aa in FAQ]},
    ],
}
jsonld = json.dumps(graph, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
json.loads(jsonld)

t = open(f"{B}/template.html").read()
rep = {
    "{{SITE}}": SITE, "{{LOGO_SYMBOLS}}": LOGO, "{{MARK_W}}": MARK_W, "{{WORD_W}}": WORD_W,
    "{{HOUSE_HERO}}": house("hero"), "{{HOUSE_INDEX}}": house("index", label="house-t"),
    "{{CROP_KITCHEN}}": CROP_K, "{{CROP_BATH}}": CROP_B, "{{CROP_WHOLE}}": CROP_W,
    "{{ROOM_BUTTONS}}": buttons, "{{ROOM_OPTIONS}}": options, "{{FAQ}}": faq_html,
    "{{JSONLD}}": jsonld, "{{ROOMS_JSON}}": rooms_json,
}
for k, v in rep.items():
    assert k in t, k
    t = t.replace(k, v)
assert "{{" not in t, re.findall(r"\{\{\w+\}\}", t)
os.makedirs(os.path.dirname(OUT), exist_ok=True)
open(OUT, "w").write(t)
# standalone logo + favicon
open(os.path.join(os.path.dirname(OUT), "logo.svg"), "w").write(
    f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {MARK_W} 68"><path fill="#1E1410" d="{a}{q}"/>{tile} fill="#F25B3A"/><path fill="#1E1410" d="{two}"/></svg>')
s = 64 / max(W, 68) * 0.78
open(os.path.join(os.path.dirname(OUT), "favicon.svg"), "w").write(
    f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="14" fill="#F25B3A"/>'
    f'<g transform="translate({(64-W*s)/2:.2f} {(64-68*s)/2+2:.2f}) scale({s:.4f})"><path fill="#1E1410" d="{a}{q}"/>{tile} fill="#1E1410"/><path fill="#F25B3A" d="{two}"/></g></svg>')
print("ok", len(t))
