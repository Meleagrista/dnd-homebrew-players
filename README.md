# Argain characters

## Folders

```
characters/
  <character>/          one folder per character, lowercase-with-dashes (lady-vex)
    character.json      who the character is (required)
    inventory.json      what they carry (required)
    backstory.md        their story, plain markdown (optional)
    images/             pictures: png, jpg or webp (optional)
    versions/           level snapshots, level-NN.json (made by the DM's toolkit)
template/               copy this folder to start a character
tools/                  the checker (don't edit)
```

**Start every character from `template/`**: copy it to `characters/<character>/` and fill it in. The Workshop tab on the website can also make one for you: its download is a single `character.json` with the inventory fields inside, which also passes.

A check runs on every push and lists anything that doesn't follow the format below.

## Format

- **Every field stays in the file, and every entry in a list has every key.** Never delete a line. If you don't use something, leave it empty: `""` for text, `[]` for a list, `{}` for a group, `null` for a number you don't know yet, `false` for a yes/no.
- JSON, two-space indent, UTF-8. Text goes in quotes (`"Fighter"`), numbers and `true`/`false`/`null` don't (`5`).
- Fields and keys stay in the template's order. `template/` has every field. Each list there holds one example entry with every key: copy it for each entry you need, or delete it to leave the list empty `[]`. Replace every `[text in brackets]`; the check complains about any left.

## Fields

`character.json` holds every field below except Inventory; `inventory.json` holds the Inventory fields.

**Who they are**

| Field | Example | Notes |
|---|---|---|
| `name` | `"Lady Vex"` | |
| `player` | `"Martín"` | your name, always written the same way |
| `status` | `"alive"` | `alive`, `dead`, `retired` or `benched` |
| `status_note` | `"Fell to the lich"` | |
| `class` | `"Wizard"` | your main class |
| `subclass` | `"School of Evocation"` | `""` before you get one |
| `level` | `5` | level in your main class |
| `classes` | `[]` | only for multiclass: one **class entry** per class (below) |
| `race` | `"Half-Elf"` | |
| `background` | `"Sage"` | |
| `alignment` | `"Chaotic Good"` | |
| `xp` | `""` | or a number |

**Numbers**

| Field | Example | Notes |
|---|---|---|
| `scores` | `{"STR": 8, "DEX": 14, "CON": 14, "INT": 16, "WIS": 12, "CHA": 10}` | final scores, race bonuses included |
| `skills` | `{"proficient": ["Arcana"], "expertise": []}` | |
| `saves` | `[]` | `[]` = your class's usual saves; or e.g. `["WIS", "CHA"]` |
| `ac` | `15` | without the shield; `null` = worked out |
| `shield_bonus` | `""` | `"+2"` with a shield |
| `init_bonus` | `0` | extra initiative (Alert: `5`) |
| `speed` | `"30 ft."` | |
| `hp_max` | `32` | `null` = worked out |
| `senses` | `"Darkvision 60 ft."` | |
| `check_bonus` | `{}` | extra on every check of one ability, e.g. `{"CHA": 3}` |
| `proficiencies` | `{"Armor": "", "Weapons": "Daggers, darts", "Tools": "", "Languages": "Common, Elvish"}` | |

**What they do**

| Field | Notes |
|---|---|
| `attacks` | a list of **attack entries** |
| `features` | a list of **feature entries**: only what the class doesn't give you (race, background, choices, subclass features not built in) |
| `trackers` | a list of **tracker entries**: extra limited uses |

**Spells**

| Field | Example | Notes |
|---|---|---|
| `casting_ability` | `""` | `""` = your class's; or `"INT"` |
| `cantrips_known` | `""` | or a number |
| `spells_known` | `""` | or a number |
| `spells` | `{"prepared_note": "", "list": {"0": [...], "1": [...]}}` | `list`: by level, `"0"` for cantrips, each a list of **spell entries**. `prepared_note`: a reminder for you, not printed |
| `favored_enemy` | `""` | rangers |
| `favored_terrain` | `""` | rangers |

**Looks and story**

| Field | Example | Notes |
|---|---|---|
| `appearance` | `{"Age": "140", "Height": "180 cm", "Weight": "70 kg", "Eyes": "Green", "Skin": "Pale", "Hair": "Black"}` | |
| `backstory` | `""` | a line or two for the sheet; the long story goes in `backstory.md` |

**Inventory** (in `inventory.json`)

| Field | Example | Notes |
|---|---|---|
| `coins` | `{"cp": 0, "sp": 0, "ep": 0, "gp": 15, "pp": 0}` | |
| `equipment` | `["Spellbook", "Dagger", "Rope (50 ft.)"]` | one item per line |
| `worn` | `{"Head": "", "Amulet": "", "Cloak": "", "Armour": "Leather armor", "Arms": "", "Belt": "", "Ring1": "", "Ring2": "", "Boots": ""}` | all nine slots, always; `""` when empty |
| `magic_items` | `[]` | a list of **magic item entries** |

## Entries in lists

Every entry has all its keys, in this order. What you can put in each:

**Class entry** (`classes`, multiclass only; list every class, the main one too)

| Key | Example | Empty |
|---|---|---|
| `class` | `"Paladin"` | |
| `level` | `5` | |
| `subclass` | `"Oath of Vengeance"` | `""` |

**Attack entry** (`attacks`). Either give `ability` + `die` + `type` and the bonus and damage are worked out, or leave those `""` and write `bonus` + `damage` yourself (for things like Divine Smite).

| Key | Example | Empty |
|---|---|---|
| `name` | `"Longsword"` | |
| `ability` | `"STR"` | `""` |
| `die` | `"1d8"` | `""` |
| `type` | `"slashing"` | `""` |
| `magic` | `1` for a +1 weapon | `0` |
| `proficient` | `true` | `true` |
| `bonus` | `"on hit"` | `""` |
| `damage` | `"+2d8 radiant"` | `""` |
| `notes` | `"Versatile 1d10"` | `""` |

**Feature entry** (`features`)

| Key | Example | Empty |
|---|---|---|
| `name` | `"Fey Ancestry"`; choices start with their box: `"Fighting Style: Defense"` | |
| `kind` | `race`, `racial feat`, `background`, `choice` or `subclass` | |
| `text` | `"Advantage against being charmed."` (short: the boxes are small) | |
| `subclass` | `true` for a subclass feature | `false` |
| `level` | `3`: the level a subclass feature is gained (needed when `subclass` is `true`) | `null` |
| `when` | `action`, `bonus`, `reaction` or `passive` | `""` |
| `replaces` | the printed feature it swaps out, e.g. `"Favoured Enemy"` | `""` |
| `tag` | text for the level circle of a replaced box, e.g. `"W1"` | `""` |

**Tracker entry** (`trackers`)

| Key | Example | Empty |
|---|---|---|
| `name` | `"Lucky"` | |
| `uses` | `3` | |
| `recharge` | `"Long rest"` | |

**Spell entry** (in `spells` → `list`)

| Key | Example | Empty |
|---|---|---|
| `name` | `"Shield"` | |
| `prepared` | `true` | `false` |
| `always` | `true` if always prepared (subclass spells are added for you) | `false` |
| `ritual` | `true` to cast it as a ritual | `false` |

**Magic item entry** (`magic_items`)

| Key | Example | Empty |
|---|---|---|
| `name` | `"Cloak of Protection"` | |
| `text` | `"+1 AC and saving throws"` | |
| `attuned` | `true` | `false` |

`tools/`, `template/` and this README come from the DM's toolkit: don't edit them here. No PDFs.
