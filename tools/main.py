"""Run the full EdgeCrafters build."""
from gen_assets import gen_char_textures, gen_vehicle_textures, gen_item_textures, pack_icon, gen_manifests
from gen_models import gen_geometry, gen_animations, gen_client_entities
from gen_bp import gen_entities, gen_items
from gen_world import gen_spawn_rules, gen_loot, gen_trades, gen_particles, gen_lang, gen_city

gen_manifests()
gen_char_textures()
gen_vehicle_textures()
gen_item_textures()
GANG_LOOT = "loot_tables/entities/gang.json"

ENTITIES = {
    "david":       dict(label="David Martinez", family=["ec_npc", "ec_edgerunner", "mob"], hp=220, dmg=10, speed=0.32, crew=True),
    "lucy":        dict(label="Lucy", family=["ec_npc", "ec_edgerunner", "mob"], hp=130, dmg=6, speed=0.3, crew=True),
    "rebecca":     dict(label="Rebecca", family=["ec_npc", "ec_edgerunner", "mob"], hp=120, dmg=9, speed=0.33, crew=True),
    "maine":       dict(label="Maine", family=["ec_npc", "ec_edgerunner", "mob"], hp=180, dmg=11, speed=0.29, crew=True, scale=1.12),
    "dorio":       dict(label="Dorio", family=["ec_npc", "ec_edgerunner", "mob"], hp=160, dmg=10, speed=0.3, crew=True, scale=1.08),
    "kiwi":        dict(label="Kiwi", family=["ec_npc", "ec_edgerunner", "mob"], hp=110, dmg=6, speed=0.3, crew=True),
    "pilar":       dict(label="Pilar", family=["ec_npc", "ec_edgerunner", "mob"], hp=100, dmg=7, speed=0.3, crew=True),
    "falco":       dict(label="Falco (Fixer)", family=["ec_npc", "ec_edgerunner", "mob"], hp=90, dmg=6, speed=0.3),
    "ripperdoc":   dict(label="Ripperdoc", family=["ec_npc", "mob"], hp=80, dmg=4, speed=0.28, trade=True),
    "cyberpsycho": dict(label="Cyberpsycho", family=["ec_gang", "ec_psycho", "mob"], hp=140, dmg=12, speed=0.42, hostile=True, scale=1.1, loot="loot_tables/entities/psycho.json"),
    "adam_smasher":dict(label="Adam Smasher", family=["ec_boss", "ec_gang", "mob"], hp=600, dmg=18, speed=0.3, hostile=True, scale=1.7, boss=True, loot="loot_tables/entities/smasher.json"),
    "tyger_thug":  dict(label="Tyger Claw Thug", family=["ec_gang", "mob"], hp=60, dmg=6, speed=0.3, hostile=True, ranged=True, shooter="ec:bullet", loot=GANG_LOOT),
    "maelstrom":   dict(label="Maelstromer", family=["ec_gang", "mob"], hp=70, dmg=7, speed=0.3, hostile=True, ranged=True, shooter="ec:bullet", burst=2, loot=GANG_LOOT),
    "scav":        dict(label="Scav", family=["ec_gang", "mob"], hp=50, dmg=5, speed=0.32, hostile=True, ranged=True, shooter="ec:pellet", loot=GANG_LOOT),
    "animal":      dict(label="Animal Brawler", family=["ec_gang", "mob"], hp=95, dmg=10, speed=0.36, hostile=True, loot=GANG_LOOT),
    "wraith":      dict(label="Wraith Raider", family=["ec_gang", "mob"], hp=65, dmg=8, speed=0.34, hostile=True, loot=GANG_LOOT),
    "kusanagi":    dict(label="Kusanagi CT-3X", width=0.9, height=1.2, seat=1.05),
    "quadra":      dict(label="Quadra Turbo-R", width=1.7, height=1.5, seat=1.35),
}

EGG = {
    "david": ("1c1c22", "d22330"), "lucy": ("e8e8f0", "3cc8e6"), "rebecca": ("96ebe6", "dc3c5a"),
    "maine": ("343438", "e6a028"), "dorio": ("463a37", "c83c32"), "kiwi": ("202226", "3cc878"),
    "pilar": ("302e34", "e1dcbe"), "falco": ("694624", "c84632"), "ripperdoc": ("23242c", "46c8e6"),
    "cyberpsycho": ("0f0f0f", "ff2828"), "adam_smasher": ("37373c", "ff2828"),
    "tyger_thug": ("141414", "dc283c"), "maelstrom": ("191919", "c82828"), "scav": ("284642", "78c85a"),
    "animal": ("7d5237", "c87828"), "wraith": ("2a2624", "9696a0"),
    "kusanagi": ("be1e28", "00dcc8"), "quadra": ("c8191e", "fad228"),
}

ITEMS = {
    "david_pistol":    dict(name="\u00a77Militech \u00a7fMT-12 Pistol", dmg=6, hand=True, cd=0.35, cat="ec_pistol"),
    "rebecca_shotgun": dict(name="\u00a77\"\u00a7dGuts\u00a77\" - Rebecca's Shotgun", dmg=7, hand=True, cd=2.0, cat="ec_shotgun", foil=True),
    "kang_tao_smg":    dict(name="\u00a77Kang Tao \u00a7fSMG", dmg=4, hand=True, cd=0.25, cat="ec_smg"),
    "arasaka_katana":  dict(name="\u00a77Arasaka \u00a7fThermal Katana", dmg=10, hand=True, dur=800, foil=True),
    "monowire":        dict(name="\u00a77Militech \u00a7fMonowire", dmg=9, hand=True, cd=1.0, cat="ec_monowire", foil=True),
    "sandevistan":     dict(name="\u00a7bMilitech \"Fujin\" Sandevistan \u00a77(right-click to install)", foil=True, menu="items"),
    "gorilla_arms":    dict(name="\u00a7eGorilla Arms \u00a77(right-click to install)", foil=True, menu="items"),
    "mantis_blades":   dict(name="\u00a7bArasaka Mantis Blades \u00a77(right-click to install)", foil=True, menu="items"),
    "kiroshi_optics":  dict(name="\u00a7bKiroshi Optics Mk.II \u00a77(right-click to install)", foil=True, menu="items"),
    "subdermal_armor": dict(name="\u00a7bSubdermal Armor Weave \u00a77(right-click to install)", foil=True, menu="items"),
    "reflex_tuner":    dict(name="\u00a7bReflex Tuner \u00a77(right-click to install)", foil=True, menu="items"),
    "neural_link":     dict(name="\u00a7dNeural Link \u00a77(use: Sandevistan / sneak+use: Optic Scan)", foil=True),
    "maxdoc":          dict(name="\u00a7fMax-Doc \u00a77(instant heal)", stack=16, menu="items"),
    "suppressant":     dict(name="\u00a7bCyberpsychosis Suppressant \u00a77(restores humanity)", stack=16, menu="items"),
    "eddies":          dict(name="\u00a76Eddies \u00a77(right-click to bank)", stack=64, menu="items"),
    "shard":           dict(name="\u00a79Data Shard", stack=64, menu="items"),
    "kusanagi_key":    dict(name="\u00a77Keys: \u00a7cKusanagi CT-3X", menu="items"),
    "quadra_key":      dict(name="\u00a77Keys: \u00a7cQuadra Turbo-R", menu="items"),
    "city_projector":  dict(name="\u00a7bNight City Projector \u00a77(use to build the district)", foil=True, menu="items"),
}

gen_geometry()
gen_animations()
gen_client_entities(ENTITIES, EGG)
gen_entities(ENTITIES, GANG_LOOT)
gen_items(ITEMS)
gen_spawn_rules()
gen_loot()
gen_trades()
gen_particles()
gen_lang({cid: spec["label"] for cid, spec in ENTITIES.items()})
gen_city()

from gen_assets import pack_icon
pack_icon(__import__("os").path.join(__import__("common").BP, "pack_icon.png"))
pack_icon(__import__("os").path.join(__import__("common").RP, "pack_icon.png"))
print("Build complete.")

def package():
    import zipfile
    import os
    from common import ROOT as ROOT_DIR, BP as BP_DIR, RP as RP_DIR
    dist = os.path.join(ROOT_DIR, "dist")
    os.makedirs(dist, exist_ok=True)
    for name, src in (("EdgeCrafters_BP.mcpack", BP_DIR), ("EdgeCrafters_RP.mcpack", RP_DIR)):
        path = os.path.join(dist, name)
        if os.path.exists(path):
            os.remove(path)
        with zipfile.ZipFile(path, "w", zipfile.ZIP_DEFLATED) as z:
            for root, _, files in os.walk(src):
                for f in files:
                    full = os.path.join(root, f)
                    z.write(full, os.path.relpath(full, src))
    print("Packaged .mcpack files in dist/")

package()
