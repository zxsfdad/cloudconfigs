# Cloud configs

## Set up once
1. Sign in to github.com, press **+ > New repository**, name it (for example `client-configs`) and make it **Public**.
2. Press **uploading an existing file** and drag in this folder's `configs` folder, `README.md` and `gen.py`. Commit.
3. Press **Add file > Create new file**, type `.github/workflows/index.yml` as the name, paste the contents of
   that file from this folder, and commit. It rebuilds `configs/index.json` whenever you add a config.
4. In game, open **Configs**, type `yourname/client-configs` (not the full web address), press **Refresh**, then **Load**.

## Add your own
In the menu, type a name, press **Save file**, and upload the file into `configs/`
(letters, numbers, `-` and `_` only, 32 characters at most).

## Recommended configs
Starting points, not tested in game. They turn combat and movement modules on or off and tune delays.
They leave your keybinds and visuals alone. Set your trigger keys and slot numbers after loading.

| Config | For | Turns on |
|---|---|---|
| crystal | Crystal PvP | Auto Crystal, Auto Hit Crystal, totem helpers, Sprint |
| anchor | Anchor / crystal | crystal, plus Anchor Macro, Safe Anchor, Air Place |
| sword | Sword duels | TriggerBot, Aim Assist, WTap, Jump Reset, Sprint |
| axe | Axe and shield | TriggerBot, Shield Break, WTap, Jump Reset, Sprint |
| mace | Mace | Auto Mace with stun slam, Pearl Catch, Sprint |
| pot | Potion PvP | Auto Pot, TriggerBot, WTap, Jump Reset, Sprint |
| smp | Survival | Auto Tool, totem helpers, Sprint |

Use them only where the server's rules allow it.
