# LL Battle Sim datasets

The browser simulator keeps its core datasets embedded in `LL Battle Sim.html` so the roster and Loomipedia do not need a runtime data fetch. These JSON/text files are matching repository snapshots for maintenance and review.

| File | Entries / content | Use |
|---|---:|---|
| `loomians.json` | 398 species/form roster entries | Loomian names and types |
| `abilities.json` | 292 abilities | Descriptions and regular/secret/Soul Burst possessors |
| `moves.json` | 466 moves | Type, category, strength, accuracy and Energy |
| `items.json` | 57 items | Item effect descriptions |
| `soul-burst-source.txt` | 483 source lines | Soul Burst form names, stats, abilities and Soul Moves |

The supplied files do not establish every base stat or individual learnset. The simulator continues to mark unknown data rather than silently filling gaps. The separate SauceSoy calculator includes its own full Loomian, move and set data under `damage-calculator/`.

Reference links supplied with the project:
- https://loomian-legacy.fandom.com/wiki/List_of_Loomians_by_height_and_weight
- https://loomian-legacy.fandom.com/wiki/List_of_Loomians_by_base_stats
- https://loomian-legacy.fandom.com/wiki/Ability
- https://github.com/SauceSoy/Damage-Calculator

The embedded simulator snapshots were extracted from the source-backed data arrays already present in `LL Battle Sim.html`; the Soul Burst source is preserved as text.
