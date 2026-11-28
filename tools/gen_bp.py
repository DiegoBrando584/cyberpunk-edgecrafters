"""Behavior pack entity + item definitions for EdgeCrafters."""
from common import W, BP
import os

def bp_entity(cid, spec):
    is_vehicle = cid in ("kusanagi", "quadra")
    if is_vehicle:
        return {
            "format_version": "1.13.0",
            "minecraft:entity": {
                "description": {"identifier": f"ec:{cid}", "is_spawnable": True, "is_summonable": True},
                "components": {
                    "minecraft:type_family": {"family": ["ec_vehicle", "mob"]},
                    "minecraft:health": {"value": 120, "max": 120},
                    "minecraft:collision_box": {"width": spec["width"], "height": spec["height"]},
                    "minecraft:rideable": {"seat_count": 1, "family_types": ["player"],
                                           "interact_text": "action.interact.ride",
                                           "seats": {"position": [0.0, spec["seat"], 0.1]}},
                    "minecraft:physics": {},
                    "minecraft:pushable": {"is_pushable": False, "is_pushable_by_piston": True},
                    "minecraft:knockback_resistance": {"value": 1.0},
                    "minecraft:nameable": {},
                    "minecraft:conditional_bandwidth_optimization": {}
                }
            }
        }
    hostile = spec.get("hostile", False)
    crew = spec.get("crew", False)
    comps = {
        "minecraft:type_family": {"family": spec["family"]},
        "minecraft:health": {"value": spec["hp"], "max": spec["hp"]},
        "minecraft:collision_box": {"width": 0.6, "height": 1.8},
        "minecraft:movement": {"value": spec["speed"]},
        "minecraft:navigation.walk": {"can_path_over_water": True, "avoid_water": False, "can_walk": True},
        "minecraft:movement.basic": {},
        "minecraft:jump.static": {},
        "minecraft:physics": {},
        "minecraft:pushable": {"is_pushable": True, "is_pushable_by_piston": True},
        "minecraft:nameable": {"always_show": True, "allow_name_tag_renaming": True},
        "minecraft:conditional_bandwidth_optimization": {}
    }
    if spec.get("scale", 1) != 1:
        comps["minecraft:scale"] = {"value": spec["scale"]}
    if spec.get("boss"):
        comps["minecraft:knockback_resistance"] = {"value": 1.0}
        comps["minecraft:fire_immune"] = {}
    if spec.get("loot"):
        comps["minecraft:loot"] = {"table": spec["loot"]}
    if hostile:
        comps["minecraft:despawn"] = {"despawn_from_distance": {}}
        comps["minecraft:attack"] = {"damage": spec["dmg"]}
        comps["minecraft:follow_range"] = {"value": 32, "max": 32}
        comps["minecraft:behavior.hurt_by_target"] = {"priority": 1}
        comps["minecraft:behavior.nearest_attackable_target"] = {
            "priority": 3, "must_see": True, "reselect_targets": True, "within_radius": 24,
            "entity_types": [{"filters": {"test": "is_family", "subject": "other", "value": "player"}, "max_dist": 24}]}
        if spec.get("ranged"):
            comps["minecraft:shooter"] = {"def": spec["shooter"]}
            comps["minecraft:behavior.ranged_attack"] = {
                "priority": 2, "attack_interval_min": 1.0, "attack_interval_max": 2.0,
                "attack_radius": 14, "burst_shots": spec.get("burst", 1)}
        else:
            comps["minecraft:behavior.melee_box_attack"] = {
                "priority": 2, "cooldown_time": 1.0, "reach_multiplier": 1.4, "track_target": True}
        comps["minecraft:behavior.random_stroll"] = {"priority": 6, "speed_multiplier": 0.7}
        comps["minecraft:behavior.look_at_player"] = {"priority": 7, "look_distance": 8}
        comps["minecraft:behavior.random_look_around"] = {"priority": 8}
    else:
        comps["minecraft:persistent"] = {}
        comps["minecraft:behavior.random_stroll"] = {"priority": 6, "speed_multiplier": 0.6}
        comps["minecraft:behavior.look_at_player"] = {"priority": 5, "look_distance": 8}
        comps["minecraft:behavior.random_look_around"] = {"priority": 7}
        if crew:
            comps["minecraft:attack"] = {"damage": spec["dmg"]}
            comps["minecraft:follow_range"] = {"value": 24, "max": 24}
            comps["minecraft:behavior.hurt_by_target"] = {"priority": 1}
            comps["minecraft:behavior.nearest_attackable_target"] = {
                "priority": 3, "must_see": True, "within_radius": 20,
                "entity_types": [{"filters": {"test": "is_family", "subject": "other", "value": "ec_gang"}, "max_dist": 20}]}
            comps["minecraft:behavior.melee_box_attack"] = {"priority": 2, "cooldown_time": 1.2, "reach_multiplier": 1.4, "track_target": True}
    if spec.get("trade"):
        comps["minecraft:trade_table"] = {
            "display_name": "Ripperdoc", "table": "trade_tables/ripperdoc.json",
            "persist_trades": True, "new_screen": True}
        comps["minecraft:trade_resupply"] = {}
        comps["minecraft:behavior.trade_with_player"] = {"priority": 2}
    return {"format_version": "1.20.60", "minecraft:entity": {
        "description": {"identifier": f"ec:{cid}", "is_spawnable": True, "is_summonable": True},
        "components": comps}}

def projectile(eid, dmg, explode=None):
    on_hit = {"impact_damage": {"damage": dmg, "knockback": True}, "remove_on_hit": {},
              "particle_on_hit": {"on_entity_hit": True, "on_other_hit": True, "num_particles": 6, "particle_type": "ec:impact"}}
    if explode:
        on_hit["explosion"] = {"fuse_sense": False, "fuse_lit": True, "power": 2,
                               "causes_fire": False, "destroy_affected_by_griefing": True}
    return {"format_version": "1.10.0", "minecraft:entity": {
        "description": {"identifier": f"ec:{eid}", "is_spawnable": False, "is_summonable": True},
        "components": {
            "minecraft:collision_box": {"width": 0.25, "height": 0.25},
            "minecraft:physics": {},
            "minecraft:pushable": {"is_pushable": False, "is_pushable_by_piston": False},
            "minecraft:projectile": dict({"gravity": 0.02, "inertia": 0.999, "uncertainty_base": 1.5,
                                          "uncertainty_multiplier": 1, "power": 2.0, "anchor": 1,
                                          "offset": [0, 0.1, 0], "hit_sound": "bow.hit"}, on_hit=on_hit)
        }}}

def bp_item(iid, spec):
    comps = {
        "minecraft:icon": iid,
        "minecraft:display_name": {"value": spec["name"]},
        "minecraft:max_stack_size": spec.get("stack", 1),
    }
    if spec.get("hand"):
        comps["minecraft:hand_equipped"] = True
    if spec.get("dmg"):
        comps["minecraft:damage"] = spec["dmg"]
        comps["minecraft:durability"] = {"max_durability": spec.get("dur", 400)}
        comps["minecraft:enchantable"] = {"slot": "sword", "value": 10}
    if spec.get("cd"):
        comps["minecraft:cooldown"] = {"category": spec.get("cat", "ec_gear"), "duration": spec["cd"]}
    if spec.get("foil"):
        comps["minecraft:foil"] = True
    return {"format_version": "1.21.0", "minecraft:item": {
        "description": {"identifier": f"ec:{iid}", "menu_category": {"category": spec.get("menu", "equipment")}},
        "components": comps}}

def gen_entities(ENTITIES, GANG_LOOT):
    for cid, spec in ENTITIES.items():
        W(os.path.join(BP, "entities", f"{cid}.json"), bp_entity(cid, spec))
    W(os.path.join(BP, "entities", "ec.bullet.json"), projectile("bullet", 5))
    W(os.path.join(BP, "entities", "ec.pellet.json"), projectile("pellet", 3))
    W(os.path.join(BP, "entities", "ec.rocket.json"), projectile("rocket", 14, explode=True))

def gen_items(ITEMS):
    for iid, spec in ITEMS.items():
        W(os.path.join(BP, "items", f"{iid}.json"), bp_item(iid, spec))
    from common import RP
    W(os.path.join(RP, "textures", "item_texture.json"), {
        "resource_pack_name": "edgecrafters",
        "texture_name": "atlas.items",
        "texture_data": {iid: {"textures": f"textures/items/{iid}"} for iid in ITEMS}
    })
