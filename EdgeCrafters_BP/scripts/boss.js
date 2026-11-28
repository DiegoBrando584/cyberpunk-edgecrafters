import { world, system } from "@minecraft/server";

function nearestPlayer(loc, dim, maxDist) {
  let best = null, bestD = maxDist * maxDist;
  for (const p of world.getAllPlayers()) {
    if (p.dimension.id !== dim.id) continue;
    const dx = p.location.x - loc.x, dy = p.location.y - loc.y, dz = p.location.z - loc.z;
    const d = dx * dx + dy * dy + dz * dz;
    if (d < bestD) { bestD = d; best = p; }
  }
  return best;
}

export function setupBoss() {
  system.runInterval(() => {
    for (const dimId of ["overworld", "nether", "the_end"]) {
      let smashers = [];
      try { smashers = world.getDimension(dimId).getEntities({ type: "ec:adam_smasher" }); } catch (e) { continue; }
      for (const s of smashers) {
        const target = nearestPlayer(s.location, s.dimension, 28);
        if (!target) continue;
        const eye = { x: s.location.x, y: s.location.y + 2.4, z: s.location.z };
        const dx = target.location.x - eye.x;
        const dy = target.location.y + 0.5 - eye.y;
        const dz = target.location.z - eye.z;
        const len = Math.hypot(dx, dy, dz) || 1;
        let rocket;
        try { rocket = s.dimension.spawnEntity("ec:rocket", eye); } catch (e) { continue; }
        try {
          rocket.getComponent("minecraft:projectile").shoot({ x: dx / len * 1.4, y: dy / len * 1.4 + 0.25, z: dz / len * 1.4 });
        } catch (e) { }
        try { s.dimension.spawnParticle("ec:impact", eye); } catch (e) { }
      }
    }
  }, 60);
}
