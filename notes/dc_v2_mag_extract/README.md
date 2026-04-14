# DC V2 Mag Data — Extraction for VMU Pro Companion App

This folder contains mag-feeding and mag-evolution data as used by PSO **Dreamcast Ver.2**
(game codes `2OJF` / `2OEF` / `2OPF`), extracted from newserv.

## Source files in newserv

| What | File | Notes |
|---|---|---|
| Feeding tables + mag definitions | `system/item-tables/ItemPMT-dc-v2.prs` | Symlinks to `ItemPMT-pc-v2.prs` — DC V2 and PC V2 are the same game and ship byte-identical PMTs |
| Evolution table (`evolution_number`) | `system/item-tables/ItemMagEdit-dc-v2.prs` | Symlinks to `ItemMagEdit-pc-v2.prs` (same reason) |
| Evolution **rules** (hard‑coded C++) | `src/Items.cc`, `apply_mag_feed_result()` (lines 268–484) | Sega hardcoded the rules into the game client; they are NOT in any data file |
| Mag strength flags | `src/ItemData.cc`, `compute_mag_strength_flags()` (lines 296–317) | |
| `version_has_rare_mags` | `src/Items.cc:496`: `!is_v1_or_v2(c->version())` | **False for DC V2** — DC V2 cannot evolve into rare (level-100) mags |

Version grouping (`src/Version.hh:100-102`): `DC_V2`, `PC_NTE`, `PC_V2`, `GC_NTE` all use the
same "v1_v2" ItemPMT format. DC V2 is additionally grouped with `DC_NTE`, `DC_11_2000`, `DC_V1`
via `is_v1_or_v2()`.

## Files in this folder

- `dc_v2_mag_data.json` — machine‑readable dump (mag defs, feed tables, evolution numbers)
- `mag_list.md` — per‑mag definitions (PB, trigger rates, class flags, evo number, feed_table)
- `feed_tables.md` — the 8 feeding profiles (stats gained per food item)
- `evolution_rules.md` — exact evolution logic for DC V2
- `prs_decompress.py` — minimal PRS decompressor ported from newserv
- `parse_pmt.py` — parses the decompressed PMT + MagEdit into the JSON above

## Quick facts

- **57 mag definitions** in DC V2 PMT (IDs 0x00 – 0x38).
- Evolution numbers: 0 (base), 1 (lvl 10), 2 (lvl 35), 3 (lvl 50+), **4 (rare, unreachable on DC V2)**.
- **8 feed-profile tables** (index 0–7). Each mag’s `feed_table` field selects one of them.
- 11 feedable items, in this fixed order (index 0–10):
  `Monomate, Dimate, Trimate, Monofluid, Difluid, Trifluid, Antidote, Antiparalysis, Sol Atomizer, Moon Atomizer, Star Atomizer`.
- Each feed entry produces: `def, pow, dex, mind, iq, synchro` (all signed int8).
- Stat cap: each of DEF/POW/DEX/MIND is capped at 100 in-game units (stored as ×100 on wire).
  The newserv update routine clamps so that at total level 200 no single stat can exceed 99.
- `synchro` is clamped to `[0, 120]`; `iq` is clamped to `[0, 200]`.
- Mag level = `(def + pow + dex + mind) / 100` (sum of ×100 stats divided by 100).

See the other files in this directory for the extracted tables.
