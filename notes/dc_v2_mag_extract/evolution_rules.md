# DC V2 Mag Evolution Rules

Source: `src/Items.cc:268-484` `apply_mag_feed_result()`, with
`version_has_rare_mags = false` (because `is_v1_or_v2(DC_V2) == true`).

## Stat strength flags

`compute_mag_strength_flags()` (`src/ItemData.cc:296-317`). Let
`P = pow/100`, `D = dex/100`, `M = mind/100`. Result bits:

| Bit | Meaning |
|---|---|
| `0x008` | POW is strictly greater than both DEX and MIND |
| `0x010` | DEX is strictly greater than both POW and MIND |
| `0x020` | MIND is strictly greater than both POW and DEX |
| `0x100` | Two or more of POW/DEX/MIND share the highest value (tie) |

In the evolution rules below:
`flags & 0x108` = POW-dominant **or** tied.
`flags & 0x110` = DEX-dominant **or** tied.
`flags & 0x120` = MIND-dominant **or** tied.

## Character class IDs

| ID | Class |
|---|---|
| 0 | HUmar |
| 1 | HUnewearl |
| 2 | HUcast |
| 3 | RAmar |
| 4 | RAcast |
| 5 | RAcaseal |
| 6 | FOmarl |
| 7 | FOnewm |
| 8 | FOnewearl |

(Classes 9/10/11 do not exist on DC V2.)

`is_hunter = class in {0, 1, 2}`
`is_ranger = class in {3, 4, 5}`
`is_force  = class in {6, 7, 8}`
Note: Section ID parity (`section_id & 1`) is used in several rules.

## Level gate

After feeding, the new mag level `L = (def + pow + dex + mind) / 100` is computed.
Evolution is only checked at levels 10, 35, and multiples of 5 from 50 onward, and only if
the target mag's `evolution_number` is still greater than the current mag's.

The `evolution_number` (`n`) is a per-mag property stored in `ItemMagEdit-dc-v2.prs`:
base mag has n=0, first-stage evolutions have n=1, etc. The game compares `n` of the current
mag to the evolution threshold, and only evolves if it hasn't already reached that tier.

Stop conditions written as `evolution_number < N`, where `N` is the current check's required
tier.

## Level 10 — first evolution (`10 <= L < 35`, only if `n < 1`)

Mag becomes, based on character class:

| Class group | Target mag ID | Name |
|---|---|---|
| Hunter | `0x01` | Varuna |
| Ranger | `0x0D` | Kalki |
| Force  | `0x19` | Vritra |

## Level 35 — second evolution (`35 <= L < 50`, only if `n < 2`)

Branches only on **current mag ID** and **stat strength flags**. Character class is ignored.

### From Kalki (`0x0D`)
| Flag test | → |
|---|---|
| `flags & 0x110` (DEX-dom or tie) | `0x02` Mitra |
| `flags & 0x008` (POW-dom, no tie) | `0x03` Surya |
| `flags & 0x020` (MIND-dom, no tie) | `0x0B` Tapas |

### From Varuna (`0x01`)
| Flag test | → |
|---|---|
| `flags & 0x108` (POW-dom or tie) | `0x0E` Rudra |
| `flags & 0x010` (DEX-dom, no tie) | `0x0F` Marutah |
| `flags & 0x020` (MIND-dom, no tie) | `0x04` Vayu |

### From Vritra (`0x19`)
| Flag test | → |
|---|---|
| `flags & 0x120` (MIND-dom or tie) | `0x1A` Namuci |
| `flags & 0x008` (POW-dom, no tie) | `0x1B` Sumba |
| `flags & 0x010` (DEX-dom, no tie) | `0x14` Ashvinau |

If no bit matches, no evolution happens this check.

## Level 50+ — final evolution (`L >= 50`, `L % 5 == 0`, only if `n < 4`)

**On DC V2 the "rare mag" branch is skipped entirely** (because `version_has_rare_mags` is
false). Only the normal branch runs. `S = section_id` (0=Viridia ... 9=Purplenum); let
`S & 1` mean "odd-ID section ID" (Greennill, Skyly, Bluefull, Redria, Yellowboze; i.e.
IDs 1, 3, 5, 7, 9). Stats used below are the per-stat levels
`def = def/100`, etc.

### Hunter (classes 0, 1, 2)

| Flags | `S & 1 == 0` (V, P, B, R, W) | `S & 1 == 1` (Gr, S, Bf, Rd, Yb) |
|---|---|---|
| `& 0x108` (POW-dom/tie) | `dex < mind` ? `0x0C` Bhirava : `0x05` Varaha | `dex < mind` ? `0x08` Apsaras : `0x06` Kama |
| `& 0x010` (DEX-dom) | `mind < pow` ? `0x17` Ila : `0x13` Nandin | `mind < pow` ? `0x12` Garuda : `0x10` Yaksa |
| `& 0x020` (MIND-dom) | `pow < dex` ? `0x07` Ushasu : `0x1E` Kabanda | `pow < dex` ? `0x16` Soma : `0x24` Bana |

### Ranger (classes 3, 4, 5)

| Flags | `S & 1 == 0` | `S & 1 == 1` |
|---|---|---|
| `& 0x110` (DEX-dom/tie) | `mind < pow` ? `0x0C` Bhirava : `0x06` Kama | `mind < pow` ? `0x0A` Kaitabha : `0x05` Varaha |
| `& 0x008` (POW-dom) | `dex < mind` ? `0x0C` Bhirava : `0x06` Kama | `dex < mind` ? `0x0A` Kaitabha : `0x26` Madhu |
| `& 0x020` (MIND-dom) | `pow < dex` ? `0x08` Apsaras : `0x05` Varaha | `pow < dex` ? `0x18` Durga : `0x1E` Kabanda |

### Force (classes 6, 7, 8)

For Force, an additional `def < 45` check applies inside each flag branch.
If `def >= 45`, the result is fixed: MIND branch → `0x24` Bana, POW branch → `0x23` Andhaka,
DEX branch → `0x24` Bana.

| Flags | Condition | `S & 1 == 0` | `S & 1 == 1` |
|---|---|---|---|
| `& 0x120` (MIND-dom/tie) | `def < 45` | `pow < dex` ? `0x1E` Kabanda : `0x1C` Naga | `pow < dex` ? `0x17` Ila : `0x09` Kumara |
| `& 0x120` | `def >= 45` | `0x24` Bana | `0x24` Bana |
| `& 0x008` (POW-dom) | `def < 45` | `dex < mind` ? `0x1F` Ravana : `0x25` Naraka | `dex < mind` ? `0x1C` Naga : `0x20` Marica |
| `& 0x008` | `def >= 45` | `0x23` Andhaka | `0x23` Andhaka |
| `& 0x010` (DEX-dom) | `def < 45` | `mind < pow` ? `0x15` Ribhava : `0x11` Sita | `mind < pow` ? `0x12` Garuda : `0x0C` Bhirava |
| `& 0x010` | `def >= 45` | `0x24` Bana | `0x24` Bana |

If no flag bit matches, no evolution happens on that level-up.

## Rare mags — **NOT available on DC V2**

The lvl ≥ 100 rare-mag branch (mag IDs `0x39`–`0x41`: Sato, Bhima, Nidra,
Madhu Red, Tapas Red, Bhirava Red, Kabanda Red, Ushasu Red, Kumara Red) is gated on
`version_has_rare_mags`, which is `!is_v1_or_v2(version)`. Since `DC_V2` is a v2 version,
**this branch is never taken** — your app should not evolve mags into IDs 0x39+ for DC V2.

Also: the DC V2 PMT only contains 57 mag definitions (IDs `0x00–0x38`); anything beyond
`0x38` has no data in the DC V2 tables at all.

## Photon blast slots (trigger unlocked by evolution)

After any evolution, the new mag's `photon_blast` value (from the PMT) is added to the
player's photon-blast loadout via `ItemData::add_mag_photon_blast` (the slot assignment is
handled by the game's inventory code). See `mag_list.md` for each mag's PB ID.
