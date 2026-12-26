# Rebuilds the recommended configs:  python3 gen.py
import json, pathlib
MANAGED = ["Auto Crystal", "Auto Hit Crystal", "Anchor Macro", "Safe Anchor", "Air Place Macro", "Hover Totem",
           "Auto Inventory Totem", "Aim Assist", "TriggerBot", "Shield Break", "Auto Mace", "Auto Pot",
           "Auto Tool", "Fast Place", "Fast XP", "Sprint", "WTap", "Auto Jump Reset", "Instant Lunge",
           "Auto Pearl Catch"]
PAUSE = {"Disable when": True, "Shielding": True, "Eating": True}
CRYSTAL = {
    "Auto Crystal": {"Place ticks": 0, "Break ticks": 0, **PAUSE},
    "Auto Hit Crystal": {"Place delay": 1, "Break delay": 1, **PAUSE},
    "Auto Inventory Totem": {}, "Hover Totem": {}, "Sprint": {},
}
MELEE = {"Sprint": {}, "WTap": {"Delay ticks": 1, "Release ticks": 1, "Chance": 100}, "Auto Jump Reset": {}}
def bot(crit):
    return {"Min delay": 40, "Max delay": 90, "Charge": 100, "Criticals": crit, "Skip shields": True, "Weapons only": True}
MODES = {
    "crystal": CRYSTAL,
    "anchor": {**CRYSTAL, "Anchor Macro": {"Charge delay": 60, "Explode delay": 60, **PAUSE},
               "Safe Anchor": {"Smoothing": 2, "Speed": 1.5}, "Air Place Macro": {}},
    "sword": {**MELEE, "TriggerBot": bot("Smart"), "Aim Assist": {"Speed": 3, "Smoothing": 4}},
    "axe": {**MELEE, "TriggerBot": bot("Smart"), "Shield Break": {"Auto hit": True, "Min hit delay": 50, "Max hit delay": 120}},
    "mace": {"Sprint": {}, "Auto Mace": {"Auto attack": True, "Stun slam": True, "Swap back": True},
             "Instant Lunge": None, "Auto Pearl Catch": {}},
    "pot": {**MELEE, "TriggerBot": bot("Smart"), "Auto Pot": {"Health": 12, "Throw delay": 150, "Smoothing": 2, "Speed": 1.5}},
    "smp": {"Sprint": {}, "Auto Tool": {}, "Hover Totem": {}, "Auto Inventory Totem": {}},
}
out = pathlib.Path(__file__).parent / "configs"
for mode, on in MODES.items():
    mods = {}
    for name in MANAGED:
        settings = on.get(name)
        mods[name] = {"enabled": name in on and settings is not None}
        if settings:
            mods[name]["settings"] = settings
    (out / f"{mode}.json").write_text(json.dumps({"modules": mods}, indent=2) + "\n")
(out / "index.json").write_text(json.dumps(sorted(MODES)))
