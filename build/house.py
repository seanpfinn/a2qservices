# Generates the A2Q section drawing ("Typical Queens house, section A-Q") as inline SVG.
# Every line is a <path pathLength="1" class="ln"> so it can be drawn with stroke-dashoffset.

ROOMS = [
    # key, letter, name, blurb, tag (x,y)
    ("attic", "A", "Attic", "The space under the roof, finished into a room you actually use.", (196, 138)),
    ("basement", "B", "Basement", "Below grade and underused. Dry it out, finish it, open it up.", (318, 470)),
    ("bathroom", "B", "Bathroom", "Customized to match what you like and need, and built to work better.", (358, 186)),
    ("exterior", "E", "Exterior & Roofing", "The shell that keeps the weather out: roof, siding and the face of the house.", (148, 128)),
    ("flooring", "F", "Flooring", "New floors, one room or every room.", (306, 300)),
    ("garage", "G", "Garage", "Storage, a workshop, or a garage that finally works.", (532, 380)),
    ("addition", "H", "Home Addition", "More house on the lot you already own.", (515, 296)),
    ("hvac", "H", "HVAC", "Heating and cooling, from the basement up.", (589, 392)),
    ("kitchen", "K", "Kitchen", "The heart of your house, made to look great and work really well.", (318, 372)),
    ("laundry", "L", "Laundry Room", "A real laundry room instead of a corner of the basement.", (415, 458)),
    ("paint", "P", "Paint", "Walls, ceilings and trim. The fastest way to change a room.", (262, 326)),
    ("queens", "Q", "Queens", "The whole borough is the job site. If your home is in Queens, it's in our service area.", (280, 34)),
    ("whole", "W", "Whole House Renovation", "Everything from floors to ceilings, to give your home a fresh look.", (44, 236)),
    ("windows", "W", "Windows & Doors", "New windows and doors: more light in, fewer drafts.", (190, 360)),
    ("yard", "Y", "Yard & Deck", "The outdoor room: decks, yards and the back of the house.", (52, 362)),
]

def P(d, cls="ln"):
    return f'<path class="{cls}" pathLength="1" d="{d}"/>'

def rect(x, y, w, h):
    return f"M{x} {y}h{w}v{h}h{-w}Z"

def house(variant="index", crop=None, label=""):
    """variant: hero | index | panel"""
    g = {}
    # fills (highlight areas)
    F = {
        "attic": "M92 160L280 64L468 160Z",
        "basement": rect(92, 442, 268, 72),
        "bathroom": rect(332, 162, 136, 136),
        "garage": rect(472, 354, 86, 86),
        "addition": rect(472, 264, 86, 88),
        "kitchen": rect(292, 302, 176, 138),
        "laundry": rect(362, 442, 106, 72),
        "paint": rect(92, 302, 198, 138),
        "yard": "M14 412h76v28H14Z",
    }
    art = {
        "attic": [
            "M130 160L280 84L430 160", "M180 160V134", "M230 160V108", "M330 160V108", "M380 160V134",
            "M266 118a14 14 0 1 0 28 0a14 14 0 1 0 -28 0", "M280 104V132M266 118H294",
        ],
        "basement": [
            # stairs up from the basement
            "M202 514h16v-12h16v-12h16v-12h16v-12h16v-12h12",
            "M200 514L282 444",
            # shelves
            "M300 470h44M300 488h44M300 470v44M344 470v44",
        ],
        "bathroom": [
            "M344 270h96a6 6 0 0 1 6 6v18a6 6 0 0 1 -6 6h-96a6 6 0 0 1 -6 -6v-18a6 6 0 0 1 6 -6Z",
            "M352 270v-6", "M430 270v-46h14v8",
            rect(386, 190, 36, 34), "M404 190v34",
        ],
        "garage": [
            "M480 440v-8a8 8 0 0 1 8 -8h10l10 -14h28l10 14h6a8 8 0 0 1 8 8v8",
            "M494 440a7 7 0 1 1 14 0", "M536 440a7 7 0 1 1 14 0",
            "M478 362h74M478 372h74",
        ],
        "addition": [],
        "kitchen": [
            rect(304, 404, 156, 36), "M304 404h156", "M342 404v36M380 404v36M420 404v36",
            rect(304, 320, 52, 34), rect(412, 320, 48, 34), rect(366, 326, 38, 52), "M385 326v52M366 352h38",
            "M352 404v-6h20v6",
        ],
        "laundry": [
            rect(372, 474, 40, 40), "M380 494a12 12 0 1 0 24 0a12 12 0 1 0 -24 0",
            rect(418, 474, 40, 40), "M426 494a12 12 0 1 0 24 0a12 12 0 1 0 -24 0",
        ],
        "paint": [
            "M110 440v-24a6 6 0 0 1 6 -6h92a6 6 0 0 1 6 6v24", "M120 410v-12h80v12",
            # paint roller on an extension pole
            rect(244, 344, 30, 12), "M259 356v8h-10v36", "M249 400v30",
        ],
        "bedroom": [
            "M118 300v-30h112v30", "M118 270v-18", "M150 270v-12h48v12",
            rect(242, 190, 48, 56), "M266 190v56",
        ],
        "hvac": [
            rect(110, 462, 40, 52), "M118 476h24M118 484h24M118 492h24",
            "M130 462V452H330", "M330 452v-6",
            rect(572, 414, 34, 26), "M579 427a10 10 0 1 0 20 0a10 10 0 1 0 -20 0",
        ],
        "windows": [
            rect(150, 332, 80, 58), "M190 332v58M150 361h80",
            "M90 440V364", "M90 364a76 76 0 0 1 64 76",
        ],
        "yard": [
            "M14 412h76", "M14 418h76", "M22 418v22M54 418v22M84 418v22",
            "M14 412v-26h76M30 412v-26M46 412v-26M62 412v-26",
            "M2 440q4 -8 8 0M100 440q4 -9 8 0M592 440q3 -7 6 0",
        ],
    }
    shell = [
        # roof (exterior)
        "M74 168L280 58L486 168",
        # chimney
        "M398 112V84h22v40",
        # outer walls
        "M92 160V514", "M468 160V514", "M92 514H468",
        # garage shell
        "M468 354H560V440",
    ]
    floors = ["M92 300H468", "M92 440H560", "M92 514H468"]
    partitions = ["M332 162V300", "M290 302V404", "M360 442V514"]
    ground = "M0 440H620"

    out = []
    vb = crop or "0 0 620 540"
    cls = f"house house-{variant}"
    aria = 'aria-hidden="true"' if variant != "index" else f'role="img" aria-labelledby="{label}"'
    out.append(f'<svg class="{cls}" viewBox="{vb}" {aria} focusable="false">')
    if variant == "index":
        out.append(f'<title id="{label}">Section drawing of a typical Queens house with every room A2Q works on, labeled A to Y</title>')
    # grade hatch
    out.append('<g class="grade">' + P(ground, "ln gr") +
               "".join(P(f"M{x} 446l-10 10", "ln ht") for x in range(10, 620, 18) if not 88 < x < 476) + "</g>")
    # queens pin + whole-house glow (queens/whole use root classes)
    out.append('<g class="rm" data-k="whole"><path class="f fw" d="M92 160L280 64L468 160V514H92Z"/></g>')
    for k, d in F.items():
        out.append(f'<g class="rm" data-k="{k}"><path class="f" d="{d}"/>' + "".join(P(a) for a in art.get(k, [])) + "</g>")
    out.append('<g class="rm art" data-k="bedroom">' + "".join(P(a) for a in art["bedroom"]) + "</g>")
    out.append('<g class="rm" data-k="hvac">' + "".join(P(a) for a in art["hvac"]) + '<path class="s" d="M130 462V452H330"/></g>')
    out.append('<g class="rm" data-k="windows">' + "".join(P(a) for a in art["windows"]) +
               f'<path class="s" d="{rect(150,332,80,58)} M90 440V364"/></g>')
    out.append('<g class="rm" data-k="addition">' + P(rect(472, 264, 86, 88), "ln dash") + "</g>")
    out.append('<g class="rm" data-k="exterior">' + "".join(P(a, "ln shell") for a in shell) +
               '<path class="s" d="M74 168L280 58L486 168M398 112V84h22v40M92 160V514M468 160V514"/></g>')
    out.append('<g class="rm" data-k="flooring">' + "".join(P(a, "ln slab") for a in floors) +
               '<path class="s" d="M92 300H468M92 440H560M92 514H468"/></g>')
    out.append('<g class="parts">' + "".join(P(a) for a in partitions) + "</g>")
    # Q pin
    out.append('<g class="pin" data-k="queens"><path class="pin-line" d="M280 46V58"/></g>')
    # tags
    if variant != "panel":
        out.append('<g class="tags">')
        for i, (k, L, name, _, (x, y)) in enumerate(ROOMS):
            out.append(f'<g class="tag" data-k="{k}" style="--i:{i}" transform="translate({x} {y})">'
                       f'<g class="tg"><circle r="12"/><text dy=".36em">{L}</text></g></g>')
        out.append("</g>")
    out.append("</svg>")
    return "".join(out)

if __name__ == "__main__":
    print(len(house()))
