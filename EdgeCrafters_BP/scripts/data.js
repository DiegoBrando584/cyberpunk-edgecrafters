export const GANG_IDS = [
  "ec:tyger_thug", "ec:maelstrom", "ec:scav", "ec:animal", "ec:wraith"
];

export const CYBERWARE = {
  sandevistan:   { id: "ec:sandevistan",   label: "Militech 'Fujin' Sandevistan", cost: 35 },
  mantis_blades: { id: "ec:mantis_blades", label: "Arasaka Mantis Blades",        cost: 20 },
  gorilla_arms:  { id: "ec:gorilla_arms",  label: "Gorilla Arms",                 cost: 15 },
  kiroshi_optics:{ id: "ec:kiroshi_optics",label: "Kiroshi Optics Mk.II",         cost: 12 },
  subdermal_armor:{id: "ec:subdermal_armor",label:"Subdermal Armor Weave",        cost: 18 },
  reflex_tuner:  { id: "ec:reflex_tuner",  label: "Reflex Tuner",                 cost: 10 }
};

export const DIALOGUE = {
  "ec:david": [
    "§bDavid§f: Night City's got a way of chewing up kids like us. Keep your edge, choom.",
    "§bDavid§f: The Sandevistan isn't a toy. Every second of borrowed time gets billed later.",
    "§bDavid§f: We're not legends. We just don't know when to quit."
  ],
  "ec:lucy": [
    "§dLucy§f: The net is quiet tonight. Good — quiet means alive.",
    "§dLucy§f: Stick close. I'll keep your head straight... what's left of it.",
    "§dLucy§f: The moon over the lake... that's the dream. Not this city."
  ],
  "ec:rebecca": [
    "§5Rebecca§f: You look like you got hit by a truck. Need a doc or a drink?",
    "§5Rebecca§f: Recoil's for people with weak arms. Try my shotgun sometime.",
    "§5Rebecca§f: F*** corpos. Also f*** mornings. Mostly corpos though."
  ],
  "ec:maine": [
    "§6Maine§f: Crew sticks together. That's the whole gig, kid.",
    "§6Maine§f: Chrome piles up slow, then all at once. Watch your humanity.",
    "§6Maine§f: One last job. Everyone says that. Nobody means it."
  ],
  "ec:dorio": [
    "§6Dorio§f: Lift with your legs, punch with your chrome.",
    "§6Dorio§f: Maine talks big but he bleeds like anyone. Keep him alive out there.",
    "§6Dorio§f: You spar with me, you're buying the stimpaks after."
  ],
  "ec:kiwi": [
    "§aKiwi§f: Masks stay on. Faces get people killed.",
    "§aKiwi§f: Trust is a currency, and I'm broke on purpose.",
    "§aKiwi§f: Do the job. Get paid. Disappear. That's the manual."
  ],
  "ec:pilar": [
    "§ePilar§f: Beautful night in the city of dreams, eh?!",
    "§ePilar§f: I upgraded my chrome. You like it? You like it!",
    "§ePilar§f: Becca, put the gun down— okay okay, joking!"
  ],
  "ec:falco": [
    "§7Falco§f: Got work if you've got spine. Talk to me for a contract.",
    "§7Falco§f: Wheels are prepped. Don't scratch the paint, scratch the enemies.",
    "§7Falco§f: Get in, get out, get paid. Simple plan, complicated city."
  ]
};

export const MISSIONS = [
  { id: "gangs",  title: "§6Street Sweep§r",        desc: "Eliminate §c6§f gang operators anywhere in Night City.", target: 6,  reward: 1500 },
  { id: "shards", title: "§6Data Recovery§r",       desc: "Recover §95§f data shards from hostile operators, then report back.", target: 5,  reward: 1000 },
  { id: "psycho", title: "§6Psycho Protocol§r",     desc: "NCPD alert: a §4cyberpsycho§f is loose. Neutralize it.", target: 1,  reward: 3000, spawn: "ec:cyberpsycho" },
  { id: "smasher",title: "§6The Demon of Arasaka§r",desc: "§4Adam Smasher§f has been deployed against you. End the demon.", target: 1, reward: 10000, spawn: "ec:adam_smasher", boss: true }
];

export const COLORS = {
  brand: "\u00a7b", gold: "\u00a76", warn: "\u00a7c", good: "\u00a7a", gray: "\u00a77"
};
