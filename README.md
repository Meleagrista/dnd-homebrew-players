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

- The template lists every field and every key so you can see what exists. You may delete the ones you don't use, or leave them empty: `""` for text, `[]` for a list, `{}` for a group, `null` for a number you don't know yet, `false` for a yes/no. A missing or empty one means "not set".
- JSON, two-space indent, UTF-8. Text goes in quotes (`"Fighter"`), numbers and `true`/`false`/`null` don't (`5`).
- Keep the template's order. Each list in `template/` holds one example entry with every key: copy it for each entry you need, or delete it to leave the list empty `[]`. Replace every `[text in brackets]`; the check complains about any left.

## Fields

`character.json` holds every field below except Inventory; `inventory.json` holds the Inventory fields.

**Who they are**

| Field | Example | Notes |
|---|---|---|
| `name` | `"Lady Vex"` | |
| `player` | `"Martín"` | your name, always written the same way |
| `dm` | `"Ana"` | your DM's name: that DM sees the character on the website |
| `party` | `"rusted-swords-guild"` | the file name in `parties/`, without `.yaml`; one party at most, `""` for none |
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
| `racial_bonus` | `{"DEX": 2, "CON": 1}` | where the race's increases went (already in `scores`); `"mode": "custom"` when moved to other abilities (Tasha's Customizing Your Origin), `{"mode": "none"}` when not used; `{}` = as written |
| `skills` | `{"proficient": ["Arcana"], "expertise": []}` | `expertise`: skills with double proficiency (bards from 3rd level, rogues from 1st); list them in `proficient` too |
| `saves` | `[]` | `[]` = your class's usual saves; or e.g. `["WIS", "CHA"]` |
| `ac` | `15` | without the shield; `null` = worked out |
| `shield_bonus` | `""` | `"+2"` with a shield |
| `init_bonus` | `0` | extra initiative (Alert: `5`) |
| `speed` | `"30 ft."` | |
| `hp_max` | `32` | `null` = worked out |
| `senses` | `"Darkvision 60 ft."` | printed as a trait in the racial traits box |
| `check_bonus` | `{}` | extra on every check of one ability, e.g. `{"CHA": 3}` |
| `proficiencies` | `{"Armor": "", "Weapons": "Daggers, darts", "Tools": "", "Languages": "Common, Elvish"}` | |

**What they do**

| Field | Notes |
|---|---|
| `attacks` | a list of **attack entries** |
| `features` | a list of **feature entries**: only what the class doesn't give you (race, background, choices, subclass features not built in) |
| `trackers` | a list of **tracker entries**: extra limited uses |
| `wild_shapes` | druids: a list of **wild shape entries**, the beasts you can turn into; `[]` for everyone else |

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

## Inventory: how items are sorted

Write each item as you would say it: `"Longsword"`, `"Javelins (5)"`, `"Rope (50 ft.)"`. A number in brackets is how many you carry; any other text in brackets is a detail. Nothing else is stored: the Inventory tab picks the group and the icon from words in the name.

| Group | Words that put an item there |
|---|---|
| Weapons | sword (longsword, shortsword…), dagger, axe, mace, bow, crossbow, spear, lance, whip, club, flail, rapier, scimitar, warhammer, knife, glaive, halberd, pike, trident, maul, morningstar, sickle, sling; ammunition: javelin, arrow, bolt, dart, stake, bullet, quiver |
| Armor and shield | armor (or armour), shield, helm, mail, gauntlet |
| Instruments | lute, lyre, flute, drum, horn, viol, pipes, bagpipes, harp, fiddle, organ, dulcimer, shawm, mandolin, instrument |
| Magic items | a name from the Magic items catalog, or an item marked as magic (below) |
| Gear | everything else; the icon still follows the name: book, scroll, map, potion, flask, vial, torch, lantern, candle, rope, chain, rations, waterskin, kit, tools, pouch, bag, pack, cloak, boots, gloves, robes, clothes, costume, ring, wand, rod, staff, amulet, holy symbol, key… |

The first word that matches wins, so `"Arrow case"` is ammunition and `"Spellbook"` a book. If an item lands in the wrong group, name it more plainly (`"Quiver of arrows"`, `"Longsword"`), or add a marker word in brackets at the end: `(weapon)`, `(armor)` (or `(armour)`, `(shield)`), `(instrument)` or `(magic)` (below). `"Hurdy-gurdy (instrument)"`, `"Bone club (weapon)"`, `"Javelins (5) (weapon)"`. Markers are never shown on the Inventory tab or the sheet.

## Magic items

- **From the catalog**: write the item's name exactly as the Magic items catalog has it (capitals don't matter): `"Bag of Holding"`, `"Potion of Healing (2)"`. It shows in Magic items with its rarity colour and links to its catalog page. Homebrew items count too, by the name on their page.
- **Not in any catalog** (a one-off the DM gave you): add `(magic)` after the name: `"Grandmother's Locket (magic)"`. The word is only a marker: it is never shown on the Inventory tab or the sheet.
- **Effects and attunement**: also give the item a **magic item entry** in `magic_items` (below) with the same `name`, a short `text` and `attuned`. That entry fills the sheet's magic item lines, and an equipment line with the same name counts as magic even without `(magic)`.
- The Workshop and the sheet turn the **weapons** in `equipment` into attacks when `attacks` is empty, so a plain `"Dagger"` is enough; write an attack entry yourself for a magic weapon (`magic: 1`).

## Backstory in Spanish (or another language)

`backstory.md` can be in any language. Mark Spanish with `backstory.es.md` as the file name, or with these lines at the very top:

```markdown
---
lang: es
---
```

The page then shows an **ES** tag. If someone later writes an English version, save it next to it as `backstory.en.md` (or the Spanish one as `backstory.es.md` next to an English `backstory.md`): the Backstory tab gets an **English | Español** switch, English first.

## Entries in lists

Every key an entry can have, in order. Keys you don't use can be left out.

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
| `kind` | `"bonus"` for a bonus action attack (`"action"`, `"reaction"`); shown as a pill on the Actions tab | `""` |
| `advantage` | `true` when the attack rolls with advantage: `+13*` on the sheet, a pill on the Actions tab | `false` |

**Feature entry** (`features`)

| Key | Example | Empty |
|---|---|---|
| `name` | `"Fey Ancestry"`; choices start with their box: `"Fighting Style: Defense"` | |
| `kind` | `race`, `racial feat`, `background`, `choice` or `subclass` | |
| `text` | `"Advantage against being charmed."` (the whole text: the sheet shortens it when its box is full) | |
| `subclass` | `true` for a subclass feature | `false` |
| `level` | `3`: the level a subclass feature is gained (needed when `subclass` is `true`) | `null` |
| `when` | `action`, `bonus`, `reaction` or `passive` | `""` |
| `replaces` | the printed feature it swaps out, e.g. `"Favoured Enemy"` | `""` |
| `tag` | text for the level circle of a replaced box, e.g. `"W1"`; on a feat or `Ability Score Improvement: …` line, the level-up it came from, e.g. `"Fighter 8"` | `""` |

**Tracker entry** (`trackers`)

| Key | Example | Empty |
|---|---|---|
| `name` | `"Lucky"` | |
| `uses` | `3` | |
| `recharge` | `"Long rest"` | |

**Wild shape entry** (`wild_shapes`, druids)

| Key | Example | Empty |
|---|---|---|
| `name` | `"Wolf"`: the beast's name as in the Monsters catalog (SRD); `"Air Elemental"` for a Circle of the Moon druid of 10th level | |
| `notes` | `"seen in the Greenwood"` | `""` |

Each form's CR, AC, hit points, speeds and attacks are looked up for you and printed in the sheet's *Beasts Shapes Known* box. A form your level doesn't allow yet is printed with "(from level 8)" and greyed out on the Session tab. The Workshop's **Wild Shape forms** section picks them for you.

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
