import { system } from "@minecraft/server";
import { registerCore, hudTick } from "./cyberware.js";
import { setupMissions } from "./missions.js";
import { setupVehicles } from "./vehicles.js";
import { setupBoss } from "./boss.js";

registerCore();
setupMissions();
setupVehicles();
setupBoss();
system.runInterval(hudTick, 10);
