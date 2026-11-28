import { world, system, ItemStack, EntityDamageCause } from "@minecraft/server";
import { CYBERWARE, GANG_IDS, COLORS } from "./data.js";
import { buildCity } from "./city.js";
import { spawnVehicle } from "./vehicles.js";

const BRAND = COLORS.brand, GOLD = COLORS.gold, WARN = COLORS.warn, GOOD = COLORS.good, GRAY = COLORS.gray;

export function tick() { return system.currentTick; }

export function hasWare(player, ware) {
  return player.getDynamicProperty("cw_" + ware) === true;
}

export function wareCost(player) {
  let total = 0;
  for (const key in CYBERWARE) if (hasWare(player, key)) total += CYBERWARE[key].cost;
  return total;
}

export function humanity(player) {
  const stress = Math.max(0, player.getDynamicProperty("stress") || 0);
  return Math.max(0, 100 - wareCost(player) - Math.floor(stress));
}

export function addStress(player, amount) {
  const s = Math.max(0, (player.getDynamicProperty("stress") || 0) + amount);
  player.setDynamicProperty("stress", s);
}

export function eddies(player) {
  return player.getDynamicProperty("eddies") || 0;
}

export function pay(player, amount) {
  player.setDynamicProperty("eddies", eddies(player) + amount);
}

export function onCooldown(player, key, seconds) {
  const until = player.getDynamicProperty("cd_" + key) || 0;
  if (tick() < until) return Math.ceil((until - tick()) / 20);
  player.setDynamicProperty("cd_" + key, tick() + Math.floor(seconds * 20));
  return 0;
}

export function give(player, itemId, count) {
  try {
    const inv = player.getComponent("minecraft:inventory").container;
    inv.addItem(new ItemStack(itemId, count));
  } catch (e) { }
}

export function play(player, sound) {
  try { player.runCommand(`playsound ${sound} @a[r=24] ~ ~ ~ 1 1`); } catch (e) { }
}

export function jitter(dir, amount) {
  const d = { x: dir.x + (Math.random() - 0.5) * amount, y: dir.y + (Math.random() - 0.5) * amount * 0.5, z: dir.z + (Math.random() - 0.5) * amount };
  const len = Math.hypot(d.x, d.y, d.z) || 1;
  return { x: d.x / len, y: d.y / len, z: d.z / len };
}

function installWare(player, ware) {
  const def = CYBERWARE[ware];
  if (!def) return;
  if (hasWare(player, ware)) {
    player.sendMessage(`${WARN}${def.label} is already installed.`);
    return;
  }
  try { player.runCommand(`clear @s ${def.id} 1`); } catch (e) { }
  player.setDynamicProperty("cw_" + ware, true);
  if (!player.getDynamicProperty("has_link")) {
    give(player, "ec:neural_link", 1);
    player.setDynamicProperty("has_link", true);
  }
  addStress(player, 8);
  play(player, "random.anvil_land");
  player.sendMessage(`${BRAND}[RIPPERDOC] ${def.label} §finstalled. §7Humanity: ${humanity(player)}%`);
  if (humanity(player) < 40) player.sendMessage(`${WARN}WARNING: your mind is fraying. Find suppressants or talk to Lucy.`);
}

function activateSandevistan(player) {
  if (!hasWare(player, "sandevistan")) {
    player.sendMessage(`${GRAY}No Sandevistan installed.`);
    return;
  }
  const cd = onCooldown(player, "sandevistan", 10);
  if (cd > 0) {
    player.sendMessage(`${WARN}Sandevistan cooling down: ${cd}s`);
    return;
  }
  player.setDynamicProperty("sd_until", tick() + 100);
  player.addEffect("speed", 100, { amplifier: 3, showParticles: true });
  player.addEffect("resistance", 100, { amplifier: 1, showParticles: false });
  player.addEffect("jump_boost", 100, { amplifier: 1, showParticles: false });
  addStress(player, 10);
  play(player, "beacon.activate");
  player.sendMessage(`${BRAND}SANDEVISTAN ONLINE §7— time dilates around you.`);
}

function kiroshiScan(player) {
  if (!hasWare(player, "kiroshi_optics")) {
    player.sendMessage(`${GRAY}No Kiroshi Optics installed.`);
    return;
  }
  const cd = onCooldown(player, "kiroshi", 30);
  if (cd > 0) { player.sendMessage(`${WARN}Optics recalibrating: ${cd}s`); return; }
  const dim = player.dimension;
  try {
    for (const e of dim.getEntities({ location: player.location, maxDistance: 24 })) {
      if (e.id !== player.id && e.typeId !== "minecraft:player") {
        e.addEffect("glowing", 200, { showParticles: false });
      }
    }
  } catch (e) { }
  player.addEffect("night_vision", 300, { showParticles: false });
  play(player, "orb");
  player.sendMessage(`${BRAND}KIROSHI SCAN §7— hostile signatures highlighted.`);
}

function useMaxdoc(player) {
  const cd = onCooldown(player, "maxdoc", 5);
  if (cd > 0) { player.sendMessage(`${WARN}Injector recharge: ${cd}s`); return; }
  try { player.runCommand("clear @s ec:maxdoc 1"); } catch (e) { }
  player.addEffect("instant_health", 1, { amplifier: 1, showParticles: true });
  player.addEffect("regeneration", 100, { amplifier: 1, showParticles: false });
  play(player, "random.potion.brewed");
  player.sendMessage(`${GOOD}Max-Doc administered.`);
}

function useSuppressant(player) {
  try { player.runCommand("clear @s ec:suppressant 1"); } catch (e) { }
  player.setDynamicProperty("stress", Math.max(0, (player.getDynamicProperty("stress") || 0) - 30));
  play(player, "random.potion.brewed");
  player.sendMessage(`${BRAND}Suppressant injected. §7Humanity: ${humanity(player)}%`);
}

function bankEddies(player) {
  try {
    player.runCommand("clear @s ec:eddies 1");
    pay(player, 1);
    play(player, "random.orb");
    player.onScreenDisplay.setActionBar(`${GOLD}+1 eddie §7(banked: ${eddies(player)})`);
  } catch (e) { }
}

function shootGun(player, itemId) {
  const cfg = {
    "ec:david_pistol":    { projectile: "ec:bullet", count: 1, spread: 0.06, speed: 3.2, cd: 0.35, sound: "fire.ignite" },
    "ec:rebecca_shotgun": { projectile: "ec:pellet", count: 5, spread: 0.22, speed: 2.8, cd: 2.0,  sound: "fire.ignite" },
    "ec:kang_tao_smg":    { projectile: "ec:bullet", count: 1, spread: 0.10, speed: 3.4, cd: 0.25, sound: "fire.ignite" }
  }[itemId];
  if (!cfg) return;
  const cd = onCooldown(player, itemId, cfg.cd);
  if (cd > 0) return;
  const dir = player.getViewDirection();
  const eye = player.getHeadLocation();
  const dim = player.dimension;
  for (let i = 0; i < cfg.count; i++) {
    let e;
    try { e = dim.spawnEntity(cfg.projectile, eye); } catch (err) { continue; }
    const d = jitter(dir, cfg.spread);
    try { e.getComponent("minecraft:projectile").shoot({ x: d.x * cfg.speed, y: d.y * cfg.speed, z: d.z * cfg.speed }); }
    catch (err) { try { e.applyImpulse(d); } catch (e2) { } }
    try { e.owner = player; } catch (err) { }
  }
  try { player.applyKnockback(-dir.x, -dir.z, 0.2, 0); } catch (e) { }
  try { dim.spawnParticle("ec:impact", { x: eye.x + dir.x, y: eye.y - 0.1, z: eye.z + dir.z }); } catch (e) { }
  play(player, cfg.sound);
}

function monowireSlash(player) {
  const cd = onCooldown(player, "ec:monowire", 1.0);
  if (cd > 0) return;
  const dir = player.getViewDirection();
  const dim = player.dimension;
  let hits = 0;
  try {
    for (const e of dim.getEntities({ location: player.location, maxDistance: 9 })) {
      if (e.id === player.id) continue;
      const dx = e.location.x - player.location.x, dy = e.location.y - player.location.y, dz = e.location.z - player.location.z;
      const len = Math.hypot(dx, dy, dz) || 1;
      const dot = (dx * dir.x + dy * dir.y + dz * dir.z) / len;
      if (dot > 0.8) {
        e.applyDamage(9, { cause: EntityDamageCause.entityAttack, damagingEntity: player });
        try { dim.spawnParticle("ec:monowire_slash", e.location); } catch (err) { }
        hits++;
      }
    }
  } catch (e) { }
  play(player, "item.trident.thunder");
  player.onScreenDisplay.setActionBar(hits > 0 ? `§dMonowire: ${hits} sliced` : "§7Monowire: whiff");
}

export function registerCore() {
  world.afterEvents.itemUse.subscribe(ev => {
    const p = ev.source;
    if (!p || p.typeId !== "minecraft:player" || !ev.itemStack) return;
    const id = ev.itemStack.typeId;
    switch (id) {
      case "ec:sandevistan": case "ec:mantis_blades": case "ec:gorilla_arms":
      case "ec:kiroshi_optics": case "ec:subdermal_armor": case "ec:reflex_tuner": {
        const ware = id.slice(3);
        if (hasWare(p, ware)) { activateSandevistan(p); if (ware === "kiroshi_optics") kiroshiScan(p); }
        else installWare(p, ware);
        break;
      }
      case "ec:neural_link": {
        if (p.isSneaking) kiroshiScan(p); else activateSandevistan(p);
        break;
      }
      case "ec:maxdoc": useMaxdoc(p); break;
      case "ec:suppressant": useSuppressant(p); break;
      case "ec:eddies": bankEddies(p); break;
      case "ec:david_pistol": case "ec:rebecca_shotgun": case "ec:kang_tao_smg": shootGun(p, id); break;
      case "ec:monowire": monowireSlash(p); break;
      case "ec:kusanagi_key": spawnVehicle(p, "ec:kusanagi"); break;
      case "ec:quadra_key": spawnVehicle(p, "ec:quadra"); break;
      case "ec:city_projector": buildCity(p); break;
    }
  });

  world.afterEvents.entityHitEntity.subscribe(ev => {
    const attacker = ev.damagingEntity, victim = ev.hitEntity;
    if (!attacker || attacker.typeId !== "minecraft:player") return;
    let bonus = 0;
    if (hasWare(attacker, "gorilla_arms")) bonus += 7;
    if (hasWare(attacker, "mantis_blades")) bonus += 8;
    if (bonus > 0) {
      system.run(() => {
        try {
          victim.applyDamage(bonus, { cause: EntityDamageCause.entityAttack, damagingEntity: attacker });
          if (hasWare(attacker, "mantis_blades")) {
            attacker.dimension.spawnParticle("ec:monowire_slash",
              { x: victim.location.x, y: victim.location.y + 1, z: victim.location.z });
          }
        } catch (e) { }
      });
    }
  });

  world.afterEvents.entityHurt.subscribe(ev => {
    const hurt = ev.hurtEntity;
    if (!hurt || hurt.typeId !== "minecraft:player") return;
    if (hasWare(hurt, "subdermal_armor") && ev.damage > 2) {
      const heal = Math.max(1, Math.floor(ev.damage * 0.25));
      system.run(() => {
        try {
          const hp = hurt.getComponent("minecraft:health");
          hp.setCurrentValue(Math.min(hp.effectiveMax, hp.currentValue + heal));
        } catch (e) { }
      });
    }
  });

  world.afterEvents.playerSpawn.subscribe(ev => {
    const p = ev.player;
    if (!ev.initialSpawn) return;
    if (p.getDynamicProperty("kit") !== true) {
      p.setDynamicProperty("kit", true);
      give(p, "ec:city_projector", 1);
      give(p, "ec:david_pistol", 1);
      give(p, "ec:kusanagi_key", 1);
      give(p, "ec:maxdoc", 3);
      give(p, "ec:suppressant", 2);
      give(p, "ec:eddies", 20);
      p.sendMessage(`${BRAND}==== §fCYBERPUNK: EDGECRAFTERS ${BRAND}====`);
      p.sendMessage(`${GRAY}1. Right-click the §bNight City Projector§7 to build the district.`);
      p.sendMessage(`${GRAY}2. Right-click §bcyberware§7 to install it. Right-click the §dNeural Link§7 to trigger Sandevistan; sneak+use for an Optic Scan.`);
      p.sendMessage(`${GRAY}3. Bank §6eddies§7 by right-clicking them. Buy chrome from the §fRipperdoc§7.`);
      p.sendMessage(`${GRAY}4. Take contracts from §7Falco (Fixer)§7. Mind your §dhumanity§7 — chrome costs the mind.`);
    }
  });

  system.runInterval(() => {
    for (const p of world.getAllPlayers()) {
      try {
        const stress = p.getDynamicProperty("stress") || 0;
        if (stress > 0) p.setDynamicProperty("stress", Math.max(0, stress - 0.5));
        if (hasWare(p, "reflex_tuner")) p.addEffect("speed", 60, { amplifier: 0, showParticles: false });
        const hum = humanity(p);
        if (hum < 25 && tick() % 200 === 0) {
          p.addEffect("nausea", 160, { amplifier: 0, showParticles: true });
          p.addEffect("darkness", 120, { amplifier: 0, showParticles: false });
          try { p.runCommand("camerashake add @s 0.25 1.5 rotational"); } catch (e) { }
          p.sendMessage(`${WARN}§oYour chrome whispers... the city is screaming. (CYBERPSYCHOSIS)`);
        }
        if (hum < 12 && tick() % 600 === 0) {
          const dim = p.dimension;
          const ang = Math.random() * Math.PI * 2;
          const loc = { x: p.location.x + Math.cos(ang) * 14, y: p.location.y + 1, z: p.location.z + Math.sin(ang) * 14 };
          try {
            dim.spawnEntity("ec:cyberpsycho", loc);
            p.sendMessage(`${WARN}§lA §4CYBERPSYCHO§c§l manifests from your breaking mind!`);
          } catch (e) { }
        }
      } catch (e) { }
    }
  }, 20);
}

export function hudTick() {
  for (const p of world.getAllPlayers()) {
    try {
      const hum = humanity(p);
      const filled = Math.round(hum / 10);
      const bar = "\u00a7a" + "|".repeat(filled) + "\u00a78" + "|".repeat(10 - filled);
      const parts = [`${GOLD}\u2301 ${eddies(p)} eddies`, ` ${GRAY}|`, ` \u00a7dHUMANITY ${bar} \u00a7d${hum}%`];
      const sdLeft = (p.getDynamicProperty("sd_until") || 0) - tick();
      if (sdLeft > 0) parts.push(` ${GRAY}|`, ` ${BRAND}SANDY ${Math.ceil(sdLeft / 20)}s`);
      p.onScreenDisplay.setActionBar(parts.join(""));
    } catch (e) { }
  }
}
