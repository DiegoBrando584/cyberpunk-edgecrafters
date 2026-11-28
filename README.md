# Cyberpunk: EdgeCrafters — Minecraft Bedrock Add-On

A Night City experience for Minecraft Bedrock Edition, inspired by *Cyberpunk: Edgerunners*.
Two packs: **EdgeCrafters_BP** (behavior + scripts) and **EdgeCrafters_RP** (models, skins, animations, particles).

> **Version note:** there is no Bedrock release "1.26.62". The packs target `min_engine_version 1.21.0`
> with the stable `@minecraft/server 1.13.0` Script API, so they run on 1.21.x and any newer release,
> in survival and multiplayer (all state is per-player via dynamic properties).

## Install

1. Import `dist/EdgeCrafters_RP.mcpack` and `dist/EdgeCrafters_BP.mcpack` (double-click, or move to `behavior_packs` / `resource_packs`).
2. Create/edit a world: enable both packs. The RP is linked as a dependency of the BP.
3. No experimental toggles required — scripts use stable APIs only.
4. On first spawn you receive a starter kit (see below).

## First steps in Night City

1. Right-click the **Night City Projector** in an open, flat area — it builds a 128×128 district:
   neon-clad tower blocks, a road grid, the **Afterlife** bar, an apartment block, a market row,
   and the **Arasaka Tower** megastructure, plus the whole crew and two vehicles.
2. Right-click **cyberware items** to install them at your own neural risk.
3. Right-click **eddies** to bank them; buy chrome from the **Ripperdoc** (trade menu).
4. Interact with **Falco (Fixer)** to take mercenary contracts.

## Cyberware (install by right-clicking the item)

| Cyberware | Effect |
|---|---|
| **Militech "Fujin" Sandevistan** | Right-click the Neural Link: 5s time-dilation — speed IV, resistance, jump boost, slows nearby gangers. 10s cooldown. |
| **Arasaka Mantis Blades** | Passive +8 melee damage with slash particles. |
| **Gorilla Arms** | Passive +7 melee damage. |
| **Kiroshi Optics Mk.II** | Sneak + use Neural Link: outlines entities within 24 blocks, night vision. 30s cooldown. |
| **Subdermal Armor Weave** | Restores 25% of damage taken. |
| **Reflex Tuner** | Permanent Speed I. |

Each install reduces **humanity**. Stress from Sandevistan use accumulates.

## Cyberpsychosis

- Humanity HUD bar on the actionbar: `eddies | HUMANITY ▮▮▮▮▮▮▯▯▯▯`
- Below **25%**: nausea, darkness, camera shake, warnings.
- Below **12%**: a **Cyberpsycho** can manifest from your own breaking mind.
- Remedies: **Suppressant** items (-30 stress), or talk to **Lucy** (-15 stress).

## Weapons

- **Militech MT-12 Pistol** — projectile shot, recoil.
- **"Guts" — Rebecca's Shotgun** — 5-pellet spread, 2s cooldown.
- **Kang Tao SMG** — fast fire.
- **Militech Monowire** — right-click: 9-block line slash hitting everything in front.
- **Arasaka Thermal Katana** — heavy melee blade.

## Missions (Falco the Fixer)

1. **Street Sweep** — 6 gang kills → 1,500 eddies.
2. **Data Recovery** — turn in 5 data shards → 1,000 eddies.
3. **Psycho Protocol** — bounty: kill a cyberpsycho → 3,000 eddies.
4. **The Demon of Arasaka** — boss fight vs **Adam Smasher** (600 HP, rocket volleys, knockback-immune) → 10,000 eddies + Sandevistan + Thermal Katana loot.

Gangs (**Tyger Claws, Maelstrom, Scavs, Animals, Wraiths**) spawn naturally at night and drop eddies/shards.
The crew (David, Lucy, Rebecca, Maine, Dorio, Kiwi, Pilar) has unique dialogue, fights gang members,
and will defend you.

## Vehicles

- **Kusanagi CT-3X** motorcycle and **Quadra Turbo-R** — use their keys to deploy, mount to ride:
  steer by looking, **sneak to brake**.

## Layout

```
EdgeCrafters_BP/  manifest, entities, items, scripts, functions (Night City), loot, trades, spawn rules
EdgeCrafters_RP/  manifest, geometry, animations, client entities, textures, particles, texts
tools/            deterministic Python build script that generates both packs
dist/             importable .mcpack files
```

## Rebuilding

```bash
cd tools && python3 main.py
```
Regenerates all JSON/textures/functions deterministically (UUIDs are printed per run).
