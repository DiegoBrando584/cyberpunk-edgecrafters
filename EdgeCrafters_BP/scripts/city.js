import { COLORS } from "./data.js";

export function buildCity(player) {
  player.sendMessage("\u00a7b[NIGHT CITY]\u00a7f Assembling the district... hang tight, choom.");
  try {
    player.runCommand("execute at @s run function ec/city/main");
  } catch (e) {
    try { player.dimension.runCommand(`execute positioned ${Math.floor(player.location.x)} ${Math.floor(player.location.y)} ${Math.floor(player.location.z)} run function ec/city/main`); }
    catch (e2) {
      player.sendMessage("\u00a7c[NIGHT CITY] Could not build here. Try again in the Overworld with space around you.");
    }
  }
}
