"""Geometry, animations and client entity files for EdgeCrafters RP."""
from common import W, RP
import os

def gen_geometry():
    humanoid = {
        "format_version": "1.12.0",
        "minecraft:geometry": [{
            "description": {"identifier": "geometry.ec.humanoid", "texture_width": 64, "texture_height": 64,
                            "visible_bounds_width": 2, "visible_bounds_height": 3, "visible_bounds_offset": [0, 1.5, 0]},
            "bones": [
                {"name": "root", "pivot": [0, 0, 0]},
                {"name": "body", "parent": "root", "pivot": [0, 12, 0],
                 "cubes": [{"origin": [-4, 12, -2], "size": [8, 12, 4], "uv": [0, 16]}]},
                {"name": "head", "parent": "body", "pivot": [0, 24, 0],
                 "cubes": [{"origin": [-4, 24, -4], "size": [8, 8, 8], "uv": [0, 0]}]},
                {"name": "leftArm", "parent": "body", "pivot": [4, 22, 0],
                 "cubes": [{"origin": [4, 10, -2], "size": [4, 12, 4], "uv": [32, 16], "mirror": True}]},
                {"name": "rightArm", "parent": "body", "pivot": [-4, 22, 0],
                 "cubes": [{"origin": [-8, 10, -2], "size": [4, 12, 4], "uv": [32, 16]}]},
                {"name": "leftLeg", "parent": "root", "pivot": [1.9, 12, 0],
                 "cubes": [{"origin": [0, 0, -2], "size": [4, 12, 4], "uv": [0, 48], "mirror": True}]},
                {"name": "rightLeg", "parent": "root", "pivot": [-1.9, 12, 0],
                 "cubes": [{"origin": [-4, 0, -2], "size": [4, 12, 4], "uv": [0, 48]}]}
            ]
        }]
    }
    W(os.path.join(RP, "entity", "ec.humanoid.geo.json"), humanoid)

    kusanagi = {
        "format_version": "1.12.0",
        "minecraft:geometry": [{
            "description": {"identifier": "geometry.ec.kusanagi", "texture_width": 32, "texture_height": 32,
                            "visible_bounds_width": 2, "visible_bounds_height": 2, "visible_bounds_offset": [0, 1, 0]},
            "bones": [
                {"name": "body", "pivot": [0, 8, 0], "cubes": [
                    {"origin": [-5, 4, -11], "size": [10, 8, 22], "uv": [0, 0]},
                    {"origin": [-3, 12, -4], "size": [6, 4, 8], "uv": [0, 12]},
                    {"origin": [-1, 13, -12], "size": [2, 2, 6], "uv": [16, 12]}]},
                {"name": "wheelF", "pivot": [0, 5, -10], "cubes": [
                    {"origin": [-1, 1, -14], "size": [2, 8, 8], "uv": [0, 16]}]},
                {"name": "wheelR", "pivot": [0, 5, 8], "cubes": [
                    {"origin": [-1, 1, 4], "size": [2, 8, 8], "uv": [0, 16]}]}
            ]
        }]
    }
    W(os.path.join(RP, "entity", "ec.kusanagi.geo.json"), kusanagi)

    quadra = {
        "format_version": "1.12.0",
        "minecraft:geometry": [{
            "description": {"identifier": "geometry.ec.quadra", "texture_width": 32, "texture_height": 32,
                            "visible_bounds_width": 3, "visible_bounds_height": 2, "visible_bounds_offset": [0, 1, 0]},
            "bones": [
                {"name": "body", "pivot": [0, 6, 0], "cubes": [
                    {"origin": [-7, 2, -15], "size": [14, 6, 30], "uv": [0, 0]},
                    {"origin": [-6, 8, -7], "size": [12, 8, 15], "uv": [0, 12]},
                    {"origin": [-6, 16, -3], "size": [12, 1, 8], "uv": [0, 24]}]},
                {"name": "wheelFL", "pivot": [-7, 4, -10], "cubes": [{"origin": [-8, 1, -13], "size": [2, 6, 6], "uv": [0, 26]}]},
                {"name": "wheelFR", "pivot": [7, 4, -10], "cubes": [{"origin": [6, 1, -13], "size": [2, 6, 6], "uv": [0, 26], "mirror": True}]},
                {"name": "wheelRL", "pivot": [-7, 4, 9], "cubes": [{"origin": [-8, 1, 6], "size": [2, 6, 6], "uv": [0, 26]}]},
                {"name": "wheelRR", "pivot": [7, 4, 9], "cubes": [{"origin": [6, 1, 6], "size": [2, 6, 6], "uv": [0, 26], "mirror": True}]}
            ]
        }]
    }
    W(os.path.join(RP, "entity", "ec.quadra.geo.json"), quadra)

def gen_animations():
    W(os.path.join(RP, "animations", "ec.animations.json"), {
        "format_version": "1.8.0",
        "animations": {
            "animation.ec.humanoid.idle": {
                "loop": True,
                "bones": {
                    "body": {"rotation": ["math.sin(query.anim_time * 60) * 1.2", 0, 0]},
                    "head": {"rotation": ["math.sin(query.anim_time * 40) * 2", "math.sin(query.anim_time * 25) * 4", 0]},
                    "leftArm": {"rotation": [0, 0, "math.sin(query.anim_time * 50) * 2 + 1"]},
                    "rightArm": {"rotation": [0, 0, "math.sin(query.anim_time * 50) * -2 - 1"]}
                }
            },
            "animation.ec.humanoid.walk": {
                "loop": True, "anim_time_update": "query.modified_distance_moving",
                "bones": {
                    "leftLeg": {"rotation": ["math.cos(query.anim_time * 38.17) * 45", 0, 0]},
                    "rightLeg": {"rotation": ["math.cos(query.anim_time * 38.17 + 180) * 45", 0, 0]},
                    "leftArm": {"rotation": ["math.cos(query.anim_time * 38.17 + 180) * 35", 0, 0]},
                    "rightArm": {"rotation": ["math.cos(query.anim_time * 38.17) * 35", 0, 0]},
                    "body": {"rotation": [2, 0, 0]}
                }
            },
            "animation.ec.kusanagi.idle": {"loop": True, "bones": {"body": {"rotation": [0, 0, 0]}}},
            "animation.ec.quadra.idle": {"loop": True, "bones": {"body": {"rotation": [0, 0, 0]}}}
        }
    })

def client_entity(cid, spec):
    is_vehicle = cid in ("kusanagi", "quadra")
    d = {
        "format_version": "1.10.0",
        "minecraft:client_entity": {
            "description": {
                "identifier": f"ec:{cid}",
                "materials": {"default": "entity_alphatest"},
                "textures": {"default": f"textures/entity/{cid}"},
                "geometry": {"default": f"geometry.ec.{spec.get('geo', 'humanoid' if cid not in ('kusanagi', 'quadra') else cid)}"},
                "render_controllers": ["controller.render.default"],
                "spawn_egg": {"base_color": spec["egg"][0], "overlay_color": spec["egg"][1]}
            }
        }
    }
    if not is_vehicle:
        d["minecraft:client_entity"]["description"]["animations"] = {
            "walk": "animation.ec.humanoid.walk", "idle": "animation.ec.humanoid.idle"}
        d["minecraft:client_entity"]["description"]["scripts"] = {"animate": [
            {"walk": "query.modified_move_speed > 0.1"}, {"idle": "query.modified_move_speed <= 0.1"}]}
    return d

def gen_client_entities(ENTITIES, EGG):
    for cid, spec in ENTITIES.items():
        spec = dict(spec)
        spec.setdefault("egg", EGG[cid])
        W(os.path.join(RP, "entity", f"{cid}.entity.json"), client_entity(cid, spec))
