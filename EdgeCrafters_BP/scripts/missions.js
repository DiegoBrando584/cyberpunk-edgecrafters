import { world, system, EntityDamageCause } from "@minecraft/server";
import { DIALOGUE, MISSIONS, GANG_IDS } from "./data.js";
import { eddies, pay, give, hasWare, addStress, humanity, play } from "./cyberware.js";

function activeMission(player) {
  return player.getDynamicProperty("mi_active") || "";
}

function completed(player, id) {
  const mask = (player.getDynamicProperty("mi_done") || "").split(",");
  return mask.includes(id);
}

function markDone(player, id) {
  const mask = (player.getDynamicProperty("mi_done") || "").split(",").filter(s => s);
  if (!mask.includes(id)) mask.push(id);
  player.setDynamicProperty("mi_done", mask.join(","));
}

function completeMission(player, mission) {
  pay(player, mission.reward);
  player.setDynamicProperty("mi_active", "");
  player.setDynamicProperty("mi_count", 0);
  markDone(player, mission.id);
  give(player, "ec:eddies", Math.max(1, Math.floor(mission.reward / 10)));
  player.sendMessage(`\u00a7a[FALCO] Contract complete: ${mission.title} \u00a7f+${mission.reward} eddies banked.`);
  play(player, "levelup");
}

export function setupMissions() {
  world.afterEvents.playerInteractWithEntity.subscribe(ev => {
    const p = ev.player;
    const target = ev.target;
    if (!p || !target) return;
    const type = target.typeId;

    if (type === "ec:falco") {
      const active = activeMission(p);
      if (active) {
        const m = MISSIONS.find(x => x.id === active);
        if (!m) { p.setDynamicProperty("mi_active", ""); return; }
        if (m.id === "shards") {
          const inv = p.getComponent("minecraft:inventory").container;
          let count = 0;
          for (let i = 0; i < inv.size; i++) {
            const it = inv.getItem(i);
            if (it && it.typeId === "ec:shard") count += it.amount;
          }
          if (count >= m.target) {
            let toRemove = m.target;
            for (let i = 0; i < inv.size && toRemove > 0; i++) {
              const it = inv.getItem(i);
              if (it && it.typeId === "ec:shard") {
                const take = Math.min(it.amount, toRemove);
                if (it.amount - take <= 0) inv.setItem(i, undefined); else it.amount = it.amount - take, inv.setItem(i, it);
                toRemove -= take;
              }
            }
            completeMission(p, m);
          } else {
            p.sendMessage(`\u00a77[Falco] ${m.desc} \u00a7fProgress: ${count}/${m.target} shards.`);
          }
        } else {
          p.sendMessage(`\u00a77[Falco] ${m.desc} \u00a7fProgress: ${p.getDynamicProperty("mi_count") || 0}/${m.target}.`);
        }
        return;
      }
      const next = MISSIONS.find(m => !completed(p, m.id));
      if (!next) {
        p.sendMessage("\u00a77[Falco] That's all the work I've got. You did good, choom.");
        return;
      }
      p.setDynamicProperty("mi_active", next.id);
      p.setDynamicProperty("mi_count", 0);
      p.sendMessage(`\u00a7a[CONTRACT] ${next.title}\n\u00a7f${next.desc}\n\u00a76Reward: ${next.reward} eddies`);
      if (next.spawn) {
        const dir = p.getViewDirection();
        const loc = { x: p.location.x + dir.x * 12 + 4, y: p.location.y + 1, z: p.location.z + dir.z * 12 + 4 };
        try {
          p.dimension.spawnEntity(next.spawn, loc);
          p.sendMessage(next.boss ? "\u00a7c\u00a7lADAM SMASHER: \"You're already dead, kid.\"" : "\u00a7cTarget located nearby. Track it down.");
        } catch (e) {
          p.sendMessage("\u00a7cCould not spawn target here. Try again in an open area.");
        }
      }
      return;
    }

    const lines = DIALOGUE[type];
    if (!lines) return;
    const key = "dlg_" + type;
    const idx = (p.getDynamicProperty(key) || 0) % lines.length;
    p.sendMessage(lines[idx]);
    p.setDynamicProperty(key, idx + 1);
    if (type === "ec:lucy") {
      addStress(p, -15);
      p.sendMessage(`\u00a7dLucy steadies your mind. \u00a77Humanity: ${humanity(p)}%`);
    }
    if (type === "ec:maine") {
      p.sendMessage(`\u00a76Maine checks your chrome. \u00a77Humanity: ${humanity(p)}%`);
    }
  });

  world.afterEvents.entityDie.subscribe(ev => {
    const dead = ev.deadEntity;
    const killer = ev.damageSource && ev.damageSource.damagingEntity;
    if (!dead) return;
    const isGang = GANG_IDS.includes(dead.typeId) || dead.typeId === "ec:cyberpsycho" || dead.typeId === "ec:adam_smasher";
    if (!isGang || !killer || killer.typeId !== "minecraft:player") return;
    for (const p of world.getAllPlayers()) {
      const active = activeMission(p);
      if (!active) continue;
      const m = MISSIONS.find(x => x.id === active);
      if (!m || m.id === "shards") continue;
      let relevant = false;
      if (m.id === "gangs" && GANG_IDS.includes(dead.typeId)) relevant = true;
      if (m.id === "psycho" && dead.typeId === "ec:cyberpsycho") relevant = true;
      if (m.id === "smasher" && dead.typeId === "ec:adam_smasher") relevant = true;
      if (!relevant) continue;
      const count = (p.getDynamicProperty("mi_count") || 0) + 1;
      p.setDynamicProperty("mi_count", count);
      if (count >= m.target) completeMission(p, m);
      else p.sendMessage(`\u00a77[Contract] ${m.title}: ${count}/${m.target}`);
    }
  });
}
