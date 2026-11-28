"""Spawn rules, loot, trades, particles, lang, and Night City mcfunctions."""
from common import W, BP, RP
import os, random

def gen_spawn_rules():
    def spawn_rule(eid, weight):
        return {"format_version": "1.8.0", "minecraft:spawn_rules": {
            "description": {"identifier": f"ec:{eid}", "population_control": "monster"},
            "conditions": [{
                "minecraft:spawns_on_surface": {},
                "minecraft:brightness_filter": {"min": 0, "max": 7, "adjust_for_weather": True},
                "minecraft:weight": {"default": weight},
                "minecraft:herd": {"min_size": 1, "max_size": 2},
                "minecraft:biome_filter": {"test": "has_biome_tag", "operator": "==", "value": "overworld"}
            }]}}
    for eid, wgt in [("tyger_thug", 10), ("maelstrom", 8), ("scav", 8), ("animal", 7), ("wraith", 7), ("cyberpsycho", 1)]:
        W(os.path.join(BP, "spawn_rules", f"{eid}.json"), spawn_rule(eid, wgt))

def gen_loot():
    W(os.path.join(BP, "loot_tables", "entities", "gang.json"), {
        "pools": [
            {"rolls": 1, "entries": [
                {"type": "item", "name": "ec:eddies", "weight": 70,
                 "functions": [{"function": "set_count", "count": {"min": 1, "max": 3}}]},
                {"type": "empty", "weight": 30}]},
            {"rolls": 1, "entries": [
                {"type": "item", "name": "ec:shard", "weight": 25,
                 "functions": [{"function": "set_count", "count": 1}]},
                {"type": "empty", "weight": 75}]}
        ]})
    W(os.path.join(BP, "loot_tables", "entities", "psycho.json"), {
        "pools": [{"rolls": 1, "entries": [
            {"type": "item", "name": "ec:eddies", "weight": 100,
             "functions": [{"function": "set_count", "count": {"min": 8, "max": 15}}]},
            {"type": "item", "name": "ec:suppressant", "weight": 40,
             "functions": [{"function": "set_count", "count": 1}]}]}]})
    W(os.path.join(BP, "loot_tables", "entities", "smasher.json"), {
        "pools": [{"rolls": 1, "entries": [
            {"type": "item", "name": "ec:sandevistan", "weight": 100},
            {"type": "item", "name": "ec:arasaka_katana", "weight": 100},
            {"type": "item", "name": "ec:eddies", "weight": 100,
             "functions": [{"function": "set_count", "count": {"min": 25, "max": 40}}]}]}]})

def gen_trades():
    def trade(qty, item, count=1):
        return {"wants": [{"item": "ec:eddies", "quantity": qty}],
                "gives": [{"item": item, "quantity": count}],
                "max_uses": 9999, "trader_exp": 0}
    W(os.path.join(BP, "trade_tables", "ripperdoc.json"), {"tiers": [
        {"groups": [{"trades": [
            trade(60, "ec:sandevistan"), trade(45, "ec:mantis_blades"), trade(45, "ec:gorilla_arms")]}]},
        {"groups": [{"trades": [
            trade(35, "ec:kiroshi_optics"), trade(30, "ec:subdermal_armor"), trade(25, "ec:reflex_tuner")]}]},
        {"groups": [{"trades": [
            trade(20, "ec:maxdoc", 4), trade(12, "ec:suppressant", 3),
            trade(55, "ec:rebecca_shotgun"), trade(30, "ec:quadra_key")]}]}
    ]})

def gen_particles():
    def particle(eid, rgb, speed=2.5, size=0.06, life=0.35, gravity=-9.0):
        return {"format_version": "1.10.0", "particle_effect": {
            "description": {"identifier": f"ec:{eid}",
                            "basic_render_parameters": {"material": "particles_alpha", "texture": "textures/particle/particles"}},
            "components": {
                "minecraft:emitter_rate_instant": {"num_particles": 10},
                "minecraft:emitter_lifetime_once": {"active_time": 0.5},
                "minecraft:emitter_shape_sphere": {"radius": 0.2, "direction": "outwards"},
                "minecraft:particle_initial_speed": speed,
                "minecraft:particle_lifetime_expression": {"max_lifetime": life},
                "minecraft:particle_motion_dynamic": {"linear_acceleration": [0, gravity, 0], "linear_drag_coefficient": 1.5},
                "minecraft:particle_appearance_billboard": {
                    "size": [size, size], "facing_camera_mode": "rotate_xyz",
                    "uv": {"texture_width": 128, "texture_height": 128, "uv": [0, 16], "uv_size": [8, 8]}},
                "minecraft:particle_appearance_tinting": {"color": [rgb[0], rgb[1], rgb[2], 1.0]}
            }}}
    W(os.path.join(RP, "particles", "ec.impact.json"), particle("impact", [1.0, 0.35, 0.15], speed=3.0, gravity=-12.0))
    W(os.path.join(RP, "particles", "ec.sandevistan_streak.json"), particle("sandevistan_streak", [0.2, 0.95, 0.9], speed=1.2, size=0.05, life=0.5, gravity=0.0))
    W(os.path.join(RP, "particles", "ec.monowire_slash.json"), particle("monowire_slash", [0.7, 0.35, 1.0], speed=1.5, size=0.04, life=0.4, gravity=0.0))
    W(os.path.join(RP, "particles", "ec.neon_spark.json"), particle("neon_spark", [1.0, 0.85, 0.2], speed=0.8, size=0.05, life=0.6, gravity=-2.0))

def gen_lang(labels):
    lang = "\n".join(
        [f"entity.ec:{cid}.name={labels[cid]}" for cid in labels]
        + [f"item.spawn_egg.entity.ec:{cid}.name=Spawn {labels[cid]}" for cid in labels]
        + ["pack.name=Cyberpunk: EdgeCrafters [RP]",
           "pack.description=Edgerunners textures, models and atmosphere"])
    W(os.path.join(RP, "texts", "en_US.lang"), lang + "\n")
    W(os.path.join(RP, "texts", "languages.json"), ["en_US"])
    W(os.path.join(BP, "texts", "en_US.lang"),
      "pack.name=Cyberpunk: EdgeCrafters [BP]\npack.description=Edgerunners gameplay systems\n")
    W(os.path.join(BP, "texts", "languages.json"), ["en_US"])

def gen_city():
    rng = random.Random(2077)
    clear, ground, towers, landmarks, crew = [], [], [], [], []
    L = lambda lst, s: lst.append(s)

    for x0 in range(-64, 64, 32):
        for z0 in range(-64, 64, 32):
            for y0 in (1, 9, 17, 25, 33):
                L(clear, f"fill ~{x0} ~{y0} ~{z0} ~{x0 + 31} ~{y0 + 7} ~{z0 + 31} minecraft:air")
    L(ground, "fill ~-64 ~-1 ~-64 ~63 ~-1 ~63 minecraft:gray_concrete")
    for i in range(-64, 64, 16):
        L(ground, f"fill ~{i} ~-1 ~-64 ~{i + 3} ~-1 ~63 minecraft:black_concrete")
        L(ground, f"fill ~-64 ~-1 ~{i} ~63 ~-1 ~{i + 3} minecraft:black_concrete")
    for i in range(-64, 64, 32):
        L(ground, f"setblock ~{i + 2} ~-1 ~-2 minecraft:sea_lantern")
        L(ground, f"setblock ~-2 ~-1 ~{i + 2} minecraft:sea_lantern")

    neon = ["minecraft:red_concrete", "minecraft:lime_concrete", "minecraft:cyan_concrete",
            "minecraft:magenta_concrete", "minecraft:yellow_concrete", "minecraft:light_blue_concrete"]
    lots = []
    for gx in range(8):
        for gz in range(8):
            lots.append((-64 + gx * 16 + 4, -64 + gz * 16 + 4, rng))
    for (lx, lz, r) in lots:
        w, d = r.choice([8, 9, 10]), r.choice([8, 9, 10])
        h = r.choice([8, 12, 16, 22, 28])
        if r.random() < 0.12:
            continue
        mat = r.choice(["minecraft:iron_block", "minecraft:deepslate_tiles",
                        "minecraft:light_gray_concrete", "minecraft:gray_concrete"])
        glass = "minecraft:glass" if r.random() < 0.7 else "minecraft:tinted_glass"
        n = r.choice(neon)
        L(towers, f"fill ~{lx} ~0 ~{lz} ~{lx + w} ~{h} ~{lz + d} minecraft:air")
        L(towers, f"fill ~{lx} ~0 ~{lz} ~{lx + w} ~{h} ~{lz + d} {mat} hollow")
        L(towers, f"fill ~{lx + 1} ~1 ~{lz + 1} ~{lx + w - 1} ~{h - 1} ~{lz + d - 1} minecraft:air")
        for fy in range(4, h, 5):
            L(towers, f"fill ~{lx + 1} ~{fy} ~{lz + 1} ~{lx + w - 1} ~{fy} ~{lz + d - 1} minecraft:smooth_stone_slab")
            L(towers, f"fill ~{lx + 1} ~{fy - 3} ~{lz + 1} ~{lx + w - 1} ~{fy - 3} ~{lz + 1} {glass}")
            L(towers, f"fill ~{lx + 1} ~{fy - 3} ~{lz + d - 1} ~{lx + w - 1} ~{fy - 3} ~{lz + d - 1} {glass}")
        L(towers, f"fill ~{lx} ~{h} ~{lz} ~{lx + w} ~{h} ~{lz + d} minecraft:sea_lantern")
        L(towers, f"fill ~{lx + 1} ~{h + 1} ~{lz + 1} ~{lx + w - 1} ~{h + 1} ~{lz + d - 1} {n}")
        if r.random() < 0.5:
            sx = lx + (0 if r.random() < 0.5 else w)
            L(towers, f"fill ~{sx} ~1 ~{lz} ~{sx} ~{h} ~{lz + d} {n}")

    ax, az = 22, -34
    L(landmarks, f"fill ~{ax} ~0 ~{az} ~{ax + 12} ~0 ~{az + 9} minecraft:polished_blackstone")
    for y in range(1, 6):
        L(landmarks, f"fill ~{ax} ~{y} ~{az} ~{ax + 12} ~{y} ~{az + 9} minecraft:polished_blackstone_bricks hollow")
    L(landmarks, f"fill ~{ax + 1} ~1 ~{az + 1} ~{ax + 11} ~4 ~{az + 8} minecraft:air")
    L(landmarks, f"fill ~{ax} ~5 ~{az} ~{ax + 12} ~5 ~{az + 9} minecraft:polished_blackstone")
    L(landmarks, f"fill ~{ax + 3} ~1 ~{az + 3} ~{ax + 9} ~1 ~{az + 3} minecraft:sea_lantern")
    L(landmarks, f"setblock ~{ax + 2} ~1 ~{az + 2} minecraft:barrel")
    L(landmarks, f"setblock ~{ax + 3} ~1 ~{az + 2} minecraft:barrel")
    L(landmarks, f"fill ~{ax + 1} ~1 ~{az} ~{ax + 2} ~2 ~{az} minecraft:air")
    for dx in (0, 12):
        L(landmarks, f"setblock ~{ax + dx} ~1 ~{az} minecraft:magenta_concrete")
        L(landmarks, f"setblock ~{ax + dx} ~2 ~{az} minecraft:magenta_concrete")

    apx, apz = -46, 26
    L(landmarks, f"fill ~{apx} ~0 ~{apz} ~{apx + 10} ~0 ~{apz + 8} minecraft:light_gray_concrete")
    for y in range(1, 12):
        L(landmarks, f"fill ~{apx} ~{y} ~{apz} ~{apx + 10} ~{y} ~{apz + 8} minecraft:white_concrete hollow")
    L(landmarks, f"fill ~{apx + 1} ~1 ~{apz + 1} ~{apx + 9} ~10 ~{apz + 7} minecraft:air")
    for y in range(3, 12, 4):
        L(landmarks, f"fill ~{apx + 1} ~{y} ~{apz + 1} ~{apx + 9} ~{y} ~{apz + 7} minecraft:smooth_quartz")
        L(landmarks, f"fill ~{apx + 1} ~{y} ~{apz} ~{apx + 9} ~{y + 1} ~{apz} minecraft:glass")
        L(landmarks, f"fill ~{apx + 1} ~{y} ~{apz + 8} ~{apx + 9} ~{y + 1} ~{apz + 8} minecraft:glass")
    L(landmarks, f"fill ~{apx} ~11 ~{apz} ~{apx + 10} ~11 ~{apz + 8} minecraft:sea_lantern")
    L(landmarks, f"fill ~{apx + 4} ~1 ~{apz} ~{apx + 5} ~2 ~{apz} minecraft:air")

    for k in range(6):
        mx, mz = -58 + k * 7, 44
        L(landmarks, f"fill ~{mx} ~0 ~{mz} ~{mx + 3} ~0 ~{mz + 2} minecraft:smooth_stone")
        L(landmarks, f"fill ~{mx} ~1 ~{mz} ~{mx + 3} ~1 ~{mz + 2} minecraft:air")
        L(landmarks, f"fill ~{mx} ~2 ~{mz} ~{mx + 3} ~2 ~{mz} minecraft:white_carpet")
        L(landmarks, f"setblock ~{mx} ~1 ~{mz} minecraft:barrel")
        L(landmarks, f"setblock ~{mx + 3} ~1 ~{mz + 2} minecraft:lantern")

    tx, tz, th = -34, -58, 44
    L(landmarks, f"fill ~{tx} ~0 ~{tz} ~{tx + 18} ~{th} ~{tz + 18} minecraft:black_concrete hollow")
    L(landmarks, f"fill ~{tx + 1} ~1 ~{tz + 1} ~{tx + 16} ~{th - 1} ~{tz + 16} minecraft:air")
    for fy in range(6, th, 6):
        L(landmarks, f"fill ~{tx + 1} ~{fy} ~{tz + 1} ~{tx + 16} ~{fy} ~{tz + 16} minecraft:gray_concrete")
        L(landmarks, f"fill ~{tx} ~{fy} ~{tz} ~{tx + 18} ~{fy} ~{tz} minecraft:glass")
        L(landmarks, f"fill ~{tx} ~{fy} ~{tz + 18} ~{tx + 18} ~{fy} ~{tz + 18} minecraft:glass")
    L(landmarks, f"fill ~{tx + 7} ~1 ~{tz + 7} ~{tx + 10} ~3 ~{tz + 10} minecraft:air")
    L(landmarks, f"fill ~{tx + 8} ~{th} ~{tz + 8} ~{tx + 9} ~{th + 3} ~{tz + 9} minecraft:red_concrete")
    L(landmarks, f"setblock ~{tx + 9} ~{th + 4} ~{tz + 9} minecraft:redstone_lamp")

    crew_ids = [("ec:david", 10, 2), ("ec:lucy", 8, 5), ("ec:rebecca", 12, 4), ("ec:maine", 6, 8),
                ("ec:dorio", 14, 6), ("ec:kiwi", 9, 8), ("ec:pilar", 13, 8), ("ec:falco", 16, 2), ("ec:ripperdoc", 24, 4)]
    for eid, dx, dz in crew_ids:
        L(crew, f"summon {eid} ~{dx} ~1 ~{dz}")
    L(crew, "summon ec:kusanagi ~18 ~1 ~-12")
    L(crew, "summon ec:quadra ~-20 ~1 ~8")

    W(os.path.join(BP, "functions", "ec", "city", "main.mcfunction"),
      "function ec/city/clear\nfunction ec/city/ground\nfunction ec/city/towers\n"
      "function ec/city/landmarks\nfunction ec/city/crew\n"
      "say [NIGHT CITY] District online. Welcome to Night City, choom.\n")
    W(os.path.join(BP, "functions", "ec", "city", "clear.mcfunction"), "\n".join(clear) + "\n")
    W(os.path.join(BP, "functions", "ec", "city", "ground.mcfunction"), "\n".join(ground) + "\n")
    W(os.path.join(BP, "functions", "ec", "city", "towers.mcfunction"), "\n".join(towers) + "\n")
    W(os.path.join(BP, "functions", "ec", "city", "landmarks.mcfunction"), "\n".join(landmarks) + "\n")
    W(os.path.join(BP, "functions", "ec", "city", "crew.mcfunction"), "\n".join(crew) + "\n")
