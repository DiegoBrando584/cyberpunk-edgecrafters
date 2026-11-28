"""Texture + manifest generation for EdgeCrafters."""
from common import W, canvas, rect, px, circle, save_png, C, BP, RP
import os, uuid, random

def char_tex(spec):
    img = canvas(64, 64)
    rect(img, 64, 0, 0, 32, 16, spec["hair"])
    rect(img, 64, 8, 8, 16, 16, spec["skin"])
    rect(img, 64, 9, 12, 11, 13, spec["eyes"])
    rect(img, 64, 13, 12, 15, 13, spec["eyes"])
    rect(img, 64, 11, 14, 13, 15, spec.get("mouth", C(150, 90, 80)))
    if spec.get("visor"):
        rect(img, 64, 8, 10, 16, 12, spec["visor"])
    rect(img, 64, 0, 16, 24, 32, spec["torso"])
    rect(img, 64, 4, 20, 12, 32, spec["torso"])
    rect(img, 64, 6, 22, 10, 32, spec["accent"])
    rect(img, 64, 0, 20, 4, 22, spec["accent2"])
    rect(img, 64, 20, 20, 24, 22, spec["accent2"])
    rect(img, 64, 32, 16, 48, 32, spec["arms"])
    rect(img, 64, 36, 29, 40, 32, spec.get("gloves", spec["arms"]))
    rect(img, 64, 32, 20, 48, 22, spec["accent"])
    rect(img, 64, 0, 48, 32, 64, spec["legs"])
    rect(img, 64, 0, 60, 32, 64, spec["boots"])
    return img

CHARS = {
    "david":      dict(hair=C(25, 25, 28), skin=C(222, 170, 138), eyes=C(120, 70, 40), torso=C(16, 16, 20),
                       accent=C(210, 35, 45), accent2=C(0, 225, 185), arms=C(16, 16, 20), legs=C(12, 12, 14), boots=C(140, 20, 25)),
    "lucy":       dict(hair=C(235, 235, 240), skin=C(230, 200, 185), eyes=C(230, 80, 130), visor=C(120, 200, 235),
                       torso=C(210, 214, 224), accent=C(60, 200, 230), accent2=C(40, 44, 52), arms=C(196, 200, 212), legs=C(30, 32, 38), boots=C(20, 20, 24), mouth=C(190, 120, 130)),
    "rebecca":    dict(hair=C(150, 235, 230), skin=C(240, 215, 205), eyes=C(220, 60, 90),
                       torso=C(45, 42, 52), accent=C(150, 235, 230), accent2=C(230, 200, 210), arms=C(45, 42, 52), gloves=C(240, 215, 205), legs=C(30, 28, 36), boots=C(150, 235, 230), mouth=C(200, 100, 110)),
    "maine":      dict(hair=C(20, 18, 16), skin=C(120, 78, 52), eyes=C(60, 40, 25), visor=C(230, 160, 40),
                       torso=C(52, 50, 54), accent=C(230, 160, 40), accent2=C(90, 30, 30), arms=C(60, 58, 62), gloves=C(30, 28, 28), legs=C(35, 35, 40), boots=C(25, 25, 28), mouth=C(90, 55, 45)),
    "dorio":      dict(hair=C(215, 175, 95), skin=C(225, 175, 145), eyes=C(90, 60, 35),
                       torso=C(70, 62, 55), accent=C(200, 60, 50), accent2=C(40, 40, 44), arms=C(70, 62, 55), gloves=C(35, 32, 30), legs=C(45, 42, 40), boots=C(30, 30, 32), mouth=C(160, 100, 90)),
    "kiwi":       dict(hair=C(35, 35, 40), skin=C(225, 195, 180), eyes=C(60, 200, 120), visor=C(225, 230, 230),
                       torso=C(30, 32, 36), accent=C(60, 200, 120), accent2=C(90, 95, 100), arms=C(30, 32, 36), legs=C(25, 26, 30), boots=C(20, 20, 22), mouth=C(180, 110, 100)),
    "pilar":      dict(hair=C(225, 220, 200), skin=C(190, 130, 95), eyes=C(50, 100, 60),
                       torso=C(48, 46, 52), accent=C(220, 210, 190), accent2=C(180, 60, 60), arms=C(48, 46, 52), gloves=C(190, 130, 95), legs=C(35, 35, 40), boots=C(28, 28, 30), mouth=C(140, 85, 75)),
    "falco":      dict(hair=C(160, 160, 165), skin=C(215, 165, 135), eyes=C(70, 70, 75),
                       torso=C(105, 70, 45), accent=C(200, 70, 50), accent2=C(50, 50, 55), arms=C(105, 70, 45), legs=C(40, 38, 36), boots=C(25, 25, 27), mouth=C(150, 95, 85)),
    "ripperdoc":  dict(hair=C(180, 180, 185), skin=C(220, 172, 142), eyes=C(80, 80, 85),
                       torso=C(35, 36, 44), accent=C(70, 200, 230), accent2=C(120, 125, 135), arms=C(35, 36, 44), legs=C(30, 30, 36), boots=C(22, 22, 26), mouth=C(150, 95, 85)),
    "cyberpsycho":dict(hair=C(15, 15, 15), skin=C(235, 235, 235), eyes=C(255, 40, 40),
                       torso=C(20, 20, 22), accent=C(255, 40, 40), accent2=C(120, 120, 125), arms=C(25, 25, 28), gloves=C(10, 10, 10), legs=C(18, 18, 20), boots=C(10, 10, 10), mouth=C(120, 20, 20)),
    "adam_smasher": dict(hair=C(40, 40, 42), skin=C(70, 70, 74), eyes=C(255, 40, 40), visor=C(40, 40, 44),
                       torso=C(55, 55, 60), accent=C(255, 40, 40), accent2=C(35, 35, 38), arms=C(48, 48, 52), gloves=C(30, 30, 32), legs=C(45, 45, 48), boots=C(25, 25, 28), mouth=C(60, 20, 20)),
    "tyger_thug":  dict(hair=C(18, 18, 18), skin=C(222, 172, 138), eyes=C(35, 35, 40),
                       torso=C(20, 20, 22), accent=C(220, 40, 60), accent2=C(180, 160, 60), arms=C(20, 20, 22), legs=C(18, 18, 20), boots=C(25, 25, 28)),
    "maelstrom":   dict(hair=C(220, 220, 225), skin=C(215, 190, 185), eyes=C(255, 50, 50), visor=C(90, 95, 105),
                       torso=C(25, 25, 28), accent=C(200, 40, 40), accent2=C(130, 135, 145), arms=C(30, 30, 34), legs=C(22, 22, 25), boots=C(18, 18, 20)),
    "scav":        dict(hair=C(60, 45, 35), skin=C(210, 165, 130), eyes=C(50, 110, 60),
                       torso=C(40, 70, 66), accent=C(120, 200, 90), accent2=C(90, 60, 40), arms=C(40, 70, 66), legs=C(45, 45, 50), boots=C(30, 30, 32)),
    "animal":      dict(hair=C(15, 15, 15), skin=C(125, 82, 55), eyes=C(40, 30, 25),
                       torso=C(125, 82, 55), accent=C(200, 120, 40), accent2=C(60, 40, 30), arms=C(125, 82, 55), gloves=C(200, 120, 40), legs=C(50, 48, 45), boots=C(35, 32, 30)),
    "wraith":      dict(hair=C(35, 30, 28), skin=C(205, 190, 175), eyes=C(200, 200, 210),
                       torso=C(42, 38, 36), accent=C(150, 150, 160), accent2=C(90, 80, 75), arms=C(42, 38, 36), legs=C(35, 32, 30), boots=C(22, 22, 24)),
}

def gen_char_textures():
    for cid, spec in CHARS.items():
        save_png(os.path.join(RP, "textures", "entity", f"{cid}.png"), 64, 64, char_tex(spec))

def vehicle_tex(kind):
    img = canvas(32, 32)
    if kind == "kusanagi":
        rect(img, 32, 0, 0, 32, 32, C(20, 20, 24))
        rect(img, 32, 0, 4, 32, 14, C(190, 30, 40))
        rect(img, 32, 0, 6, 32, 9, C(0, 220, 200))
        rect(img, 32, 0, 14, 32, 18, C(50, 50, 56))
    else:
        rect(img, 32, 0, 0, 32, 32, C(18, 18, 22))
        rect(img, 32, 0, 3, 32, 13, C(200, 25, 30))
        rect(img, 32, 0, 5, 32, 8, C(250, 210, 40))
        rect(img, 32, 0, 13, 32, 19, C(35, 35, 40))
        rect(img, 32, 0, 16, 32, 19, C(0, 220, 200))
    return img

def gen_vehicle_textures():
    save_png(os.path.join(RP, "textures", "entity", "kusanagi.png"), 32, 32, vehicle_tex("kusanagi"))
    save_png(os.path.join(RP, "textures", "entity", "quadra.png"), 32, 32, vehicle_tex("quadra"))

ITEM_ART = {
    "david_pistol": lambda i: [rect(i, 16, 3, 6, 12, 9, C(30, 30, 34)), rect(i, 16, 12, 6, 15, 8, C(50, 50, 56)),
                               rect(i, 16, 4, 9, 7, 14, C(60, 40, 28)), rect(i, 16, 7, 6, 8, 7, C(0, 220, 200))],
    "rebecca_shotgun": lambda i: [rect(i, 16, 1, 7, 14, 9, C(35, 35, 40)), rect(i, 16, 1, 7, 4, 11, C(80, 50, 30)),
                                  rect(i, 16, 7, 9, 10, 11, C(150, 235, 230)), rect(i, 16, 14, 7, 15, 9, C(20, 20, 22))],
    "kang_tao_smg": lambda i: [rect(i, 16, 3, 6, 12, 8, C(20, 40, 55)), rect(i, 16, 7, 8, 9, 14, C(15, 30, 42)),
                               rect(i, 16, 12, 5, 14, 7, C(0, 255, 170)), rect(i, 16, 2, 7, 3, 9, C(30, 30, 34))],
    "arasaka_katana": lambda i: ([px(i, 16, x, 13 - x, C(200, 210, 225)) for x in range(2, 12)]
        + [px(i, 16, x + 1, 13 - x, C(140, 150, 165)) for x in range(2, 11)]
        + [rect(i, 16, 11, 3, 13, 5, C(120, 30, 30)), rect(i, 16, 2, 12, 4, 14, C(20, 20, 22))]),
    "monowire": lambda i: ([px(i, 16, x, 13 - x, C(160, 80, 255)) for x in range(1, 14)]
        + [px(i, 16, x, 12 - x, C(230, 180, 255)) for x in range(2, 13)]
        + [rect(i, 16, 1, 12, 3, 14, C(40, 40, 44))]),
    "sandevistan": lambda i: [rect(i, 16, 3, 3, 13, 13, C(24, 24, 30)), rect(i, 16, 5, 5, 11, 11, C(10, 12, 16)),
                              circle(i, 16, 8, 8, 2, C(0, 230, 200)), rect(i, 16, 8, 0, 8, 3, C(210, 35, 45)), rect(i, 16, 8, 13, 8, 15, C(210, 35, 45))],
    "gorilla_arms": lambda i: [rect(i, 16, 4, 4, 12, 12, C(90, 95, 105)), rect(i, 16, 6, 2, 10, 5, C(120, 125, 135)),
                               rect(i, 16, 4, 10, 12, 12, C(60, 62, 70)), rect(i, 16, 7, 6, 9, 9, C(230, 160, 40))],
    "mantis_blades": lambda i: ([px(i, 16, x, 12 - x, C(220, 225, 235)) for x in range(3, 14)]
        + [px(i, 16, x, 14 - x, C(160, 165, 180)) for x in range(2, 13)]
        + [rect(i, 16, 3, 11, 5, 13, C(30, 30, 34)), rect(i, 16, 1, 3, 2, 5, C(30, 30, 34))]),
    "kiroshi_optics": lambda i: [rect(i, 16, 2, 4, 14, 12, C(25, 25, 30)), circle(i, 16, 8, 8, 3, C(0, 200, 220)),
                                 circle(i, 16, 8, 8, 1, C(120, 245, 255)), rect(i, 16, 3, 2, 13, 3, C(60, 65, 75))],
    "subdermal_armor": lambda i: [rect(i, 16, 3, 4, 13, 13, C(200, 160, 140)), rect(i, 16, 5, 6, 11, 11, C(150, 110, 95)),
                                  rect(i, 16, 5, 8, 11, 9, C(70, 200, 220)), rect(i, 16, 7, 6, 9, 11, C(70, 200, 220))],
    "reflex_tuner": lambda i: [rect(i, 16, 4, 3, 12, 13, C(28, 28, 34)), rect(i, 16, 7, 4, 9, 8, C(250, 210, 40)),
                               rect(i, 16, 6, 8, 8, 12, C(200, 160, 20)), rect(i, 16, 9, 7, 10, 10, C(250, 210, 40))],
    "neural_link": lambda i: [rect(i, 16, 3, 3, 13, 13, C(40, 25, 60)), rect(i, 16, 5, 5, 11, 11, C(90, 50, 160)),
                              px(i, 16, 6, 6, C(220, 180, 255)), px(i, 16, 10, 6, C(220, 180, 255)), px(i, 16, 8, 8, C(240, 220, 255)),
                              px(i, 16, 6, 10, C(220, 180, 255)), px(i, 16, 10, 10, C(220, 180, 255))],
    "maxdoc": lambda i: [rect(i, 16, 5, 2, 11, 14, C(235, 235, 240)), rect(i, 16, 7, 4, 9, 12, C(220, 40, 60)),
                         rect(i, 16, 5, 7, 11, 9, C(220, 40, 60)), rect(i, 16, 4, 1, 12, 3, C(120, 125, 135))],
    "suppressant": lambda i: [rect(i, 16, 5, 5, 11, 14, C(180, 240, 250)), rect(i, 16, 7, 2, 9, 5, C(90, 95, 105)),
                              rect(i, 16, 6, 8, 10, 12, C(40, 180, 210)), rect(i, 16, 4, 5, 5, 14, C(120, 220, 235))],
    "eddies": lambda i: [circle(i, 16, 8, 8, 5, C(240, 200, 60)), circle(i, 16, 8, 8, 3, C(200, 160, 30)),
                         rect(i, 16, 7, 5, 9, 11, C(240, 200, 60)), rect(i, 16, 6, 6, 10, 7, C(240, 200, 60))],
    "shard": lambda i: ([px(i, 16, 7, 2, C(120, 210, 255)), px(i, 16, 8, 2, C(120, 210, 255))]
        + [rect(i, 16, 6, 3, 10, 4, C(90, 190, 245)), rect(i, 16, 5, 5, 11, 8, C(60, 160, 230)),
           rect(i, 16, 6, 9, 10, 11, C(40, 120, 200)), px(i, 16, 7, 12, C(30, 90, 170)), px(i, 16, 8, 12, C(30, 90, 170))]),
    "kusanagi_key": lambda i: [rect(i, 16, 7, 3, 10, 7, C(190, 30, 40)), rect(i, 16, 8, 7, 9, 13, C(60, 60, 66)),
                               rect(i, 16, 9, 11, 12, 12, C(60, 60, 66)), rect(i, 16, 9, 9, 11, 10, C(60, 60, 66))],
    "quadra_key": lambda i: [rect(i, 16, 6, 3, 11, 7, C(30, 30, 34)), rect(i, 16, 7, 4, 10, 6, C(250, 210, 40)),
                             rect(i, 16, 8, 7, 9, 13, C(60, 60, 66)), rect(i, 16, 9, 11, 12, 12, C(60, 60, 66))],
    "city_projector": lambda i: [rect(i, 16, 3, 5, 13, 13, C(20, 30, 40)), rect(i, 16, 4, 3, 12, 5, C(0, 220, 200)),
                                 rect(i, 16, 6, 7, 10, 11, C(0, 160, 150)), rect(i, 16, 7, 8, 9, 10, C(120, 245, 235))],
}

def gen_item_textures():
    for iid, art in ITEM_ART.items():
        img = canvas(16, 16)
        art(img)
        save_png(os.path.join(RP, "textures", "items", f"{iid}.png"), 16, 16, img)

def pack_icon(path):
    img = canvas(128, 128)
    for y in range(128):
        t = y / 127
        col = C(int(30 + 90 * (1 - t)), 10, int(60 + 120 * t))
        rect(img, 128, 0, y, 128, y + 1, col)
    rng = random.Random(2077)
    for _ in range(40):
        x, y, l = rng.randrange(0, 120), rng.randrange(0, 124), rng.randrange(2, 10)
        rect(img, 128, x, y, x + l, y + 2, C(0, 230, 200, 200))
    for _ in range(30):
        x, y, l = rng.randrange(0, 124), rng.randrange(0, 128), rng.randrange(3, 12)
        rect(img, 128, x, y, x + 2, y + l, C(230, 30, 60, 180))
    rect(img, 128, 44, 30, 84, 46, C(15, 15, 18))
    rect(img, 128, 48, 36, 80, 40, C(0, 230, 200))
    rect(img, 128, 52, 56, 76, 96, C(15, 15, 18))
    rect(img, 128, 56, 62, 72, 90, C(230, 30, 60))
    save_png(path, 128, 128, img)

def gen_manifests():
    bp_uuid, bp_mod_data, bp_mod_script, rp_uuid = (str(uuid.uuid4()) for _ in range(4))
    W(os.path.join(BP, "manifest.json"), {
        "format_version": 2,
        "header": {
            "name": "Cyberpunk: EdgeCrafters [BP]",
            "description": "Edgerunners-inspired behavior pack: crew, cyberware, cyberpsychosis, eddies, missions, Night City. Requires the matching Resource Pack.",
            "uuid": bp_uuid, "version": [1, 0, 0], "min_engine_version": [1, 21, 0]
        },
        "modules": [
            {"type": "data", "uuid": bp_mod_data, "version": [1, 0, 0]},
            {"type": "script", "language": "javascript", "uuid": bp_mod_script, "version": [1, 0, 0], "entry": "scripts/main.js"}
        ],
        "dependencies": [
            {"uuid": rp_uuid, "version": [1, 0, 0]},
            {"module_name": "@minecraft/server", "version": "1.13.0"}
        ]
    })
    W(os.path.join(RP, "manifest.json"), {
        "format_version": 2,
        "header": {
            "name": "Cyberpunk: EdgeCrafters [RP]",
            "description": "Models, skins, animations, particles and Night City atmosphere for EdgeCrafters.",
            "uuid": rp_uuid, "version": [1, 0, 0], "min_engine_version": [1, 21, 0]
        },
        "modules": [{"type": "resources", "uuid": str(uuid.uuid4()), "version": [1, 0, 0]}]
    })
    print("BP uuid:", bp_uuid, "| RP uuid:", rp_uuid)
