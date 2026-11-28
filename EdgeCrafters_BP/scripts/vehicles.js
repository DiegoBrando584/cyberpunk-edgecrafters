import { world, system } from "@minecraft/server";

function getRider(vehicle) {
  try {
    const rc = vehicle.getComponent("minecraft:rideable");
    if (rc && typeof rc.getRiders === "function") {
      const riders = rc.getRiders();
      if (riders && riders.length > 0) return riders[0];
    }
  } catch (e) { }
  try {
    const rc = vehicle.getComponent("minecraft:rideable");
    if (rc && typeof rc.getRider === "function") return rc.getRider();
  } catch (e) { }
  return null;
}

export function spawnVehicle(player, typeId) {
  const dir = player.getViewDirection();
  const loc = { x: player.location.x + dir.x * 3, y: player.location.y + 0.5, z: player.location.z + dir.z * 3 };
  let v;
  try { v = player.dimension.spawnEntity(typeId, loc); }
  catch (e) { player.sendMessage("\u00a7cNot enough room to deploy the vehicle."); return; }
  player.onScreenDisplay.setActionBar("\u00a7cVehicle deployed \u00a77— ride and hold forward, sneak to brake.");
}

export function setupVehicles() {
  system.runInterval(() => {
    for (const typeId of ["ec:kusanagi", "ec:quadra"]) {
      let vehicles = [];
      try { vehicles = world.getDimension("overworld").getEntities({ type: typeId }); } catch (e) { continue; }
      for (const v of vehicles) {
        const rider = getRider(v);
        if (!rider || rider.typeId !== "minecraft:player") continue;
        try {
          if (rider.isSneaking) { v.clearVelocity(); continue; }
          const dir = rider.getViewDirection();
          const flat = Math.hypot(dir.x, dir.z) || 1;
          const speed = typeId === "ec:kusanagi" ? 0.42 : 0.36;
          try { v.clearVelocity(); } catch (e) { }
          try {
            v.applyImpulse({ x: (dir.x / flat) * speed, y: 0.08, z: (dir.z / flat) * speed });
          } catch (e) { }
          try {
            v.teleport(
              { x: v.location.x, y: v.location.y, z: v.location.z },
              { dimension: v.dimension, keepVelocity: true,
                facingLocation: { x: v.location.x + dir.x, y: v.location.y, z: v.location.z + dir.z } });
          } catch (e) { }
        } catch (e) { }
      }
    }
  }, 2);
}
