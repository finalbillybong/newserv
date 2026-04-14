# DC V2 Mag List

All 57 mag definitions from `ItemPMT-dc-v2.prs`.


Columns:
- **Evo #** — evolution number. Level gates: 0=base, 1=lvl10, 2=lvl35, 3=lvl50, 4=lvl100 (**4 is unreachable on DC V2**).
- **Feed tbl** — which of the 8 feed profiles (see `feed_tables.md`) this mag uses.
- **PB** — photon blast the mag grants when acquired/evolved into (255 = none).
- **Act / PB / LHP / Dth / Bos** — activation %, and trigger values for PB-full, low-HP, on-death, on-boss events.
- **Class flags** — 16-bit mask, bit N set = class N can equip (all DC V2 mags allow all 9 V2 classes unless otherwise noted).

| ID | Name | Evo # | Feed tbl | PB | Act | On PB full | On low HP | On death | On boss | Class flags |
|----|------|------:|---------:|:--:|----:|-----------:|----------:|---------:|--------:|:-----------|
| 0x00 | Mag | 0 | 0 | 255 ((none)) | 0 | 0 | 0 | 0 | 0 | 0x00FF (all) |
| 0x01 | Varuna | 1 | 1 | 0 (Farlla) | 40 | 8 | 0 | 0 | 4 | 0x00FF (all) |
| 0x02 | Mitra | 2 | 3 | 3 (Pilla) | 40 | 8 | 4 | 0 | 0 | 0x00FF (all) |
| 0x03 | Surya | 2 | 3 | 2 (Golla) | 50 | 8 | 6 | 0 | 4 | 0x00FF (all) |
| 0x04 | Vayu | 3 | 4 | 5 (MyllaYoulla) | 45 | 8 | 6 | 0 | 6 | 0x00FF (all) |
| 0x05 | Varaha | 3 | 4 | 2 (Golla) | 30 | 8 | 6 | 7 | 4 | 0x00FF (all) |
| 0x06 | Kama | 3 | 4 | 3 (Pilla) | 25 | 0 | 4 | 7 | 4 | 0x00FF (all) |
| 0x07 | Ushasu | 3 | 4 | 2 (Golla) | 35 | 8 | 6 | 7 | 4 | 0x00FF (all) |
| 0x08 | Apsaras | 3 | 4 | 1 (Estlla) | 25 | 8 | 8 | 7 | 8 | 0x00FF (all) |
| 0x09 | Kumara | 3 | 4 | 2 (Golla) | 35 | 6 | 6 | 7 | 6 | 0x00FF (all) |
| 0x0A | Kaitabha | 3 | 4 | 5 (MyllaYoulla) | 30 | 8 | 6 | 7 | 4 | 0x00FF (all) |
| 0x0B | Tapas | 3 | 3 | 5 (MyllaYoulla) | 45 | 8 | 6 | 0 | 6 | 0x00FF (all) |
| 0x0C | Bhirava | 3 | 4 | 3 (Pilla) | 30 | 8 | 6 | 7 | 4 | 0x00FF (all) |
| 0x0D | Kalki | 1 | 1 | 1 (Estlla) | 40 | 8 | 0 | 0 | 4 | 0x00FF (all) |
| 0x0E | Rudra | 2 | 2 | 2 (Golla) | 50 | 8 | 6 | 0 | 4 | 0x00FF (all) |
| 0x0F | Marutah | 2 | 2 | 3 (Pilla) | 40 | 8 | 4 | 0 | 0 | 0x00FF (all) |
| 0x10 | Yaksa | 3 | 5 | 2 (Golla) | 35 | 8 | 6 | 7 | 4 | 0x00FF (all) |
| 0x11 | Sita | 3 | 5 | 3 (Pilla) | 30 | 8 | 6 | 7 | 4 | 0x00FF (all) |
| 0x12 | Garuda | 3 | 5 | 3 (Pilla) | 30 | 6 | 6 | 7 | 6 | 0x00FF (all) |
| 0x13 | Nandin | 3 | 5 | 1 (Estlla) | 25 | 8 | 8 | 7 | 8 | 0x00FF (all) |
| 0x14 | Ashvinau | 3 | 2 | 3 (Pilla) | 40 | 8 | 4 | 0 | 0 | 0x00FF (all) |
| 0x15 | Ribhava | 3 | 5 | 0 (Farlla) | 25 | 8 | 8 | 7 | 8 | 0x00FF (all) |
| 0x16 | Soma | 3 | 5 | 1 (Estlla) | 25 | 8 | 8 | 7 | 8 | 0x00FF (all) |
| 0x17 | Ila | 3 | 5 | 5 (MyllaYoulla) | 25 | 0 | 6 | 7 | 4 | 0x00FF (all) |
| 0x18 | Durga | 3 | 5 | 1 (Estlla) | 25 | 8 | 8 | 7 | 8 | 0x00FF (all) |
| 0x19 | Vritra | 1 | 1 | 4 (Leilla) | 40 | 8 | 0 | 0 | 6 | 0x00FF (all) |
| 0x1A | Namuci | 2 | 2 | 5 (MyllaYoulla) | 45 | 8 | 6 | 0 | 6 | 0x00FF (all) |
| 0x1B | Sumba | 2 | 2 | 2 (Golla) | 50 | 8 | 6 | 0 | 4 | 0x00FF (all) |
| 0x1C | Naga | 3 | 6 | 5 (MyllaYoulla) | 20 | 0 | 4 | 7 | 4 | 0x00FF (all) |
| 0x1D | Pitri | 4 | 7 | 255 ((none)) | 75 | 6 | 6 | 7 | 6 | 0x00FF (all) |
| 0x1E | Kabanda | 3 | 6 | 5 (MyllaYoulla) | 25 | 8 | 4 | 7 | 4 | 0x00FF (all) |
| 0x1F | Ravana | 3 | 6 | 0 (Farlla) | 25 | 8 | 4 | 7 | 4 | 0x00FF (all) |
| 0x20 | Marica | 3 | 6 | 3 (Pilla) | 30 | 8 | 6 | 7 | 4 | 0x00FF (all) |
| 0x21 | Soniti | 4 | 7 | 255 ((none)) | 75 | 8 | 8 | 7 | 8 | 0x00FF (all) |
| 0x22 | Preta | 4 | 7 | 255 ((none)) | 75 | 4 | 4 | 7 | 4 | 0x00FF (all) |
| 0x23 | Andhaka | 3 | 6 | 1 (Estlla) | 25 | 8 | 6 | 7 | 4 | 0x00FF (all) |
| 0x24 | Bana | 3 | 6 | 1 (Estlla) | 20 | 8 | 8 | 7 | 8 | 0x00FF (all) |
| 0x25 | Naraka | 3 | 6 | 2 (Golla) | 30 | 6 | 6 | 7 | 6 | 0x00FF (all) |
| 0x26 | Madhu | 3 | 6 | 5 (MyllaYoulla) | 20 | 8 | 6 | 7 | 4 | 0x00FF (all) |
| 0x27 | Churel | 4 | 7 | 255 ((none)) | 75 | 6 | 6 | 7 | 6 | 0x00FF (all) |
| 0x28 | ROBOCHAO | 4 | 7 | 255 ((none)) | 50 | 8 | 6 | 7 | 4 | 0x00FF (all) |
| 0x29 | OPA-OPA | 4 | 7 | 255 ((none)) | 50 | 8 | 6 | 7 | 4 | 0x00FF (all) |
| 0x2A | PIAN | 4 | 7 | 255 ((none)) | 50 | 8 | 6 | 7 | 4 | 0x00FF (all) |
| 0x2B | CHAO | 4 | 7 | 255 ((none)) | 50 | 8 | 6 | 7 | 4 | 0x00FF (all) |
| 0x2C | CHU CHU | 4 | 7 | 255 ((none)) | 50 | 4 | 8 | 7 | 4 | 0x00FF (all) |
| 0x2D | KAPU KAPU | 4 | 7 | 255 ((none)) | 50 | 8 | 6 | 7 | 4 | 0x00FF (all) |
| 0x2E | ANGEL'S WING | 4 | 7 | 255 ((none)) | 50 | 4 | 8 | 7 | 4 | 0x00EF (no RAcast, FOnewearl) |
| 0x2F | DEVIL'S WING | 4 | 7 | 255 ((none)) | 50 | 8 | 6 | 7 | 4 | 0x00EF (no RAcast, FOnewearl) |
| 0x30 | ELENOR | 4 | 7 | 255 ((none)) | 50 | 4 | 8 | 7 | 4 | 0x00D7 (no RAmar, RAcaseal, FOnewearl) |
| 0x31 | MARK3 | 4 | 7 | 255 ((none)) | 0 | 0 | 0 | 0 | 0 | 0x00FF (all) |
| 0x32 | MASTER SYSTEM | 4 | 7 | 255 ((none)) | 15 | 8 | 0 | 0 | 4 | 0x00FF (all) |
| 0x33 | GENESIS | 4 | 7 | 255 ((none)) | 30 | 8 | 6 | 0 | 4 | 0x00FF (all) |
| 0x34 | SEGA SATURN | 4 | 7 | 255 ((none)) | 50 | 8 | 6 | 7 | 4 | 0x00FF (all) |
| 0x35 | DREAMCAST | 4 | 7 | 255 ((none)) | 70 | 8 | 6 | 7 | 4 | 0x00FF (all) |
| 0x36 | HAMBURGER | 4 | 7 | 255 ((none)) | 50 | 8 | 6 | 7 | 4 | 0x00FF (all) |
| 0x37 | PANZER'S TAIL | 4 | 7 | 255 ((none)) | 50 | 4 | 8 | 7 | 4 | 0x00FF (all) |
| 0x38 | DAVIL'S TAIL | 4 | 7 | 255 ((none)) | 50 | 8 | 6 | 7 | 4 | 0x00FF (all) |

## Trigger-rate flag meanings

Each event (PB-full / low-HP / on-death / on-boss) has both a value and a flag byte.
The in-game percent chance is computed as follows, where `step_synchro` is:

| Synchro | step_synchro |
|---|---|
| 0–30 | 0 |
| 31–60 | 15 |
| 61–80 | 25 |
| 81–100 | 30 |
| 101–120 | 35 |

And the flag’s action is:

| flag | chance = |
|---|---|
| 0 | activation |
| 1 | activation + step_synchro |
| 2 | step_synchro |
| 3 | activation − 10 |
| 4 | step_synchro − 10 |
| other | 0 (never) |

(Flag bytes are stored at offsets 0x0C–0x0F of each MagV2 struct — see `parse_pmt.py` for raw values.)