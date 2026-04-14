# DC V2 Mag Feeding Tables

8 feeding profiles (`feed_table` 0–7). Each mag uses one of these — look up which in `mag_list.md`.

Each entry is the signed delta applied to the mag's stats when that food is fed.
Stat updates:
- `def/pow/dex/mind` (per 0.01 increment, clamped so no stat exceeds 99 at total level 200;
  negative deltas with magnitude > existing fractional part are ignored).
- `iq` is added and clamped to `[0, 200]`.
- `synchro` is added and clamped to `[0, 120]`.

## Feed table 0

Used by: 0x00 Mag

| # | Food | Item ID | DEF | POW | DEX | MIND | IQ | Synchro |
|---|------|---------|----:|----:|----:|-----:|---:|--------:|
| 0 | Monomate | `0x03000000` | +5 | +40 | +5 | +0 | +3 | +2 |
| 1 | Dimate | `0x03000100` | +10 | +45 | +5 | +0 | +3 | +2 |
| 2 | Trimate | `0x03000200` | +15 | +50 | +10 | +0 | +4 | +3 |
| 3 | Monofluid | `0x03010000` | +5 | +0 | +5 | +40 | +3 | +2 |
| 4 | Difluid | `0x03010100` | +10 | +0 | +5 | +45 | +3 | +2 |
| 5 | Trifluid | `0x03010200` | +15 | +0 | +10 | +50 | +4 | +3 |
| 6 | Antidote | `0x03060000` | +5 | +10 | +40 | +0 | +3 | +2 |
| 7 | Antiparalysis | `0x03060100` | +5 | +0 | +40 | +10 | +3 | +2 |
| 8 | Sol Atomizer | `0x03030000` | +15 | +30 | +15 | +25 | +1 | +3 |
| 9 | Moon Atomizer | `0x03040000` | +15 | +25 | +15 | +30 | +1 | +3 |
| 10 | Star Atomizer | `0x03050000` | +25 | +25 | +25 | +25 | +5 | +5 |

## Feed table 1

Used by: 0x01 Varuna, 0x0D Kalki, 0x19 Vritra

| # | Food | Item ID | DEF | POW | DEX | MIND | IQ | Synchro |
|---|------|---------|----:|----:|----:|-----:|---:|--------:|
| 0 | Monomate | `0x03000000` | +5 | +10 | +0 | +0 | +0 | +0 |
| 1 | Dimate | `0x03000100` | +5 | +15 | +3 | +0 | +1 | +1 |
| 2 | Trimate | `0x03000200` | +8 | +20 | +6 | -5 | +2 | +2 |
| 3 | Monofluid | `0x03010000` | +5 | +0 | +0 | +10 | +0 | +0 |
| 4 | Difluid | `0x03010100` | +5 | +0 | +3 | +15 | +1 | +1 |
| 5 | Trifluid | `0x03010200` | +8 | -5 | +6 | +20 | +2 | +2 |
| 6 | Antidote | `0x03060000` | +0 | +5 | +14 | +0 | +1 | +0 |
| 7 | Antiparalysis | `0x03060100` | +0 | +0 | +14 | +5 | +0 | +1 |
| 8 | Sol Atomizer | `0x03030000` | +9 | +9 | +8 | +0 | +2 | -2 |
| 9 | Moon Atomizer | `0x03040000` | +9 | +0 | +8 | +9 | -2 | +2 |
| 10 | Star Atomizer | `0x03050000` | +14 | +14 | +14 | +14 | +3 | +3 |

## Feed table 2

Used by: 0x0E Rudra, 0x0F Marutah, 0x14 Ashvinau, 0x1A Namuci, 0x1B Sumba

| # | Food | Item ID | DEF | POW | DEX | MIND | IQ | Synchro |
|---|------|---------|----:|----:|----:|-----:|---:|--------:|
| 0 | Monomate | `0x03000000` | +0 | +9 | +0 | -5 | -1 | +0 |
| 1 | Dimate | `0x03000100` | +4 | +13 | +0 | -10 | +0 | +1 |
| 2 | Trimate | `0x03000200` | +6 | +16 | +4 | -15 | +1 | +2 |
| 3 | Monofluid | `0x03010000` | +0 | -5 | +0 | +9 | -1 | +0 |
| 4 | Difluid | `0x03010100` | +4 | -10 | +0 | +13 | +0 | +1 |
| 5 | Trifluid | `0x03010200` | +6 | -15 | +4 | +16 | +2 | +1 |
| 6 | Antidote | `0x03060000` | -5 | +4 | +11 | -5 | +1 | -1 |
| 7 | Antiparalysis | `0x03060100` | -5 | -5 | +11 | +4 | +0 | +0 |
| 8 | Sol Atomizer | `0x03030000` | +0 | +11 | +5 | -5 | -2 | +2 |
| 9 | Moon Atomizer | `0x03040000` | +5 | -5 | +0 | +11 | +1 | -1 |
| 10 | Star Atomizer | `0x03050000` | +6 | +8 | +6 | +8 | +2 | +2 |

## Feed table 3

Used by: 0x02 Mitra, 0x03 Surya, 0x0B Tapas

| # | Food | Item ID | DEF | POW | DEX | MIND | IQ | Synchro |
|---|------|---------|----:|----:|----:|-----:|---:|--------:|
| 0 | Monomate | `0x03000000` | +0 | +4 | +0 | +0 | -1 | +0 |
| 1 | Dimate | `0x03000100` | +5 | +7 | +0 | -5 | +0 | +1 |
| 2 | Trimate | `0x03000200` | +4 | +14 | +4 | -10 | +1 | +2 |
| 3 | Monofluid | `0x03010000` | +0 | +0 | +0 | +4 | +0 | +0 |
| 4 | Difluid | `0x03010100` | +5 | -5 | +0 | +7 | +1 | +0 |
| 5 | Trifluid | `0x03010200` | +4 | -10 | +4 | +14 | +2 | +1 |
| 6 | Antidote | `0x03060000` | +0 | +0 | +5 | +0 | +3 | -3 |
| 7 | Antiparalysis | `0x03060100` | -5 | -5 | +20 | -5 | +0 | +2 |
| 8 | Sol Atomizer | `0x03030000` | -10 | +8 | +5 | +8 | -2 | +2 |
| 9 | Moon Atomizer | `0x03040000` | +7 | +6 | -8 | +6 | +2 | -2 |
| 10 | Star Atomizer | `0x03050000` | +7 | +7 | +7 | +7 | +2 | +2 |

## Feed table 4

Used by: 0x04 Vayu, 0x05 Varaha, 0x06 Kama, 0x07 Ushasu, 0x08 Apsaras, 0x09 Kumara, 0x0A Kaitabha, 0x0C Bhirava

| # | Food | Item ID | DEF | POW | DEX | MIND | IQ | Synchro |
|---|------|---------|----:|----:|----:|-----:|---:|--------:|
| 0 | Monomate | `0x03000000` | -5 | +9 | -5 | +0 | -1 | +1 |
| 1 | Dimate | `0x03000100` | +0 | +11 | +0 | -10 | +0 | +1 |
| 2 | Trimate | `0x03000200` | +3 | +14 | +0 | -15 | +1 | +0 |
| 3 | Monofluid | `0x03010000` | -5 | +0 | -5 | +9 | -1 | +1 |
| 4 | Difluid | `0x03010100` | +0 | -10 | +0 | +11 | +0 | +1 |
| 5 | Trifluid | `0x03010200` | +3 | -15 | +0 | +14 | +1 | +0 |
| 6 | Antidote | `0x03060000` | -5 | -5 | +15 | -5 | -1 | +1 |
| 7 | Antiparalysis | `0x03060100` | +6 | -3 | +0 | -3 | +3 | -2 |
| 8 | Sol Atomizer | `0x03030000` | +5 | +21 | -5 | -20 | -2 | +3 |
| 9 | Moon Atomizer | `0x03040000` | -5 | -20 | +5 | +21 | +0 | +2 |
| 10 | Star Atomizer | `0x03050000` | +5 | +5 | +5 | +5 | +2 | +2 |

## Feed table 5

Used by: 0x10 Yaksa, 0x11 Sita, 0x12 Garuda, 0x13 Nandin, 0x15 Ribhava, 0x16 Soma, 0x17 Ila, 0x18 Durga

| # | Food | Item ID | DEF | POW | DEX | MIND | IQ | Synchro |
|---|------|---------|----:|----:|----:|-----:|---:|--------:|
| 0 | Monomate | `0x03000000` | -4 | +13 | -5 | -5 | -1 | +1 |
| 1 | Dimate | `0x03000100` | +0 | +16 | +0 | -15 | +1 | +0 |
| 2 | Trimate | `0x03000200` | +3 | +19 | +0 | -20 | +0 | +1 |
| 3 | Monofluid | `0x03010000` | -4 | -5 | -5 | +13 | -1 | +1 |
| 4 | Difluid | `0x03010100` | +0 | -15 | +0 | +16 | +1 | +0 |
| 5 | Trifluid | `0x03010200` | +3 | -20 | +0 | +19 | +0 | +1 |
| 6 | Antidote | `0x03060000` | +5 | -6 | +6 | -5 | +1 | +0 |
| 7 | Antiparalysis | `0x03060100` | +0 | -4 | +14 | -10 | +1 | -1 |
| 8 | Sol Atomizer | `0x03030000` | +4 | +17 | -5 | -15 | -1 | +3 |
| 9 | Moon Atomizer | `0x03040000` | -10 | -15 | +5 | +21 | +0 | +1 |
| 10 | Star Atomizer | `0x03050000` | +4 | +6 | +4 | +6 | +2 | +2 |

## Feed table 6

Used by: 0x1C Naga, 0x1E Kabanda, 0x1F Ravana, 0x20 Marica, 0x23 Andhaka, 0x24 Bana, 0x25 Naraka, 0x26 Madhu

| # | Food | Item ID | DEF | POW | DEX | MIND | IQ | Synchro |
|---|------|---------|----:|----:|----:|-----:|---:|--------:|
| 0 | Monomate | `0x03000000` | -3 | +9 | -3 | -4 | +1 | -1 |
| 1 | Dimate | `0x03000100` | +0 | +11 | +0 | -10 | +0 | +1 |
| 2 | Trimate | `0x03000200` | +3 | +14 | +0 | -15 | +0 | +1 |
| 3 | Monofluid | `0x03010000` | -3 | -4 | -3 | +9 | +1 | -1 |
| 4 | Difluid | `0x03010100` | +0 | -10 | +0 | +11 | +0 | +1 |
| 5 | Trifluid | `0x03010200` | +3 | -15 | +0 | +14 | +0 | +1 |
| 6 | Antidote | `0x03060000` | +0 | +6 | +9 | -15 | -1 | +1 |
| 7 | Antiparalysis | `0x03060100` | +0 | -15 | +9 | +6 | +3 | -2 |
| 8 | Sol Atomizer | `0x03030000` | +9 | -20 | -5 | +17 | -1 | +2 |
| 9 | Moon Atomizer | `0x03040000` | -3 | +17 | +7 | -20 | +2 | +0 |
| 10 | Star Atomizer | `0x03050000` | +0 | +10 | +0 | +10 | +2 | +2 |

## Feed table 7

Used by: 0x1D Pitri, 0x21 Soniti, 0x22 Preta, 0x27 Churel, 0x28 ROBOCHAO, 0x29 OPA-OPA, 0x2A PIAN, 0x2B CHAO, 0x2C CHU CHU, 0x2D KAPU KAPU, 0x2E ANGEL'S WING, 0x2F DEVIL'S WING, 0x30 ELENOR, 0x31 MARK3, 0x32 MASTER SYSTEM, 0x33 GENESIS, 0x34 SEGA SATURN, 0x35 DREAMCAST, 0x36 HAMBURGER, 0x37 PANZER'S TAIL, 0x38 DAVIL'S TAIL

| # | Food | Item ID | DEF | POW | DEX | MIND | IQ | Synchro |
|---|------|---------|----:|----:|----:|-----:|---:|--------:|
| 0 | Monomate | `0x03000000` | -5 | +20 | -15 | -5 | +0 | -1 |
| 1 | Dimate | `0x03000100` | +0 | +25 | -10 | -16 | +1 | +0 |
| 2 | Trimate | `0x03000200` | +5 | +29 | -5 | -27 | +0 | +1 |
| 3 | Monofluid | `0x03010000` | -10 | -5 | -10 | +20 | +0 | -1 |
| 4 | Difluid | `0x03010100` | -5 | -16 | -5 | +25 | +1 | +0 |
| 5 | Trifluid | `0x03010200` | -5 | -27 | +5 | +29 | +0 | +1 |
| 6 | Antidote | `0x03060000` | -10 | -10 | +28 | -10 | +1 | -1 |
| 7 | Antiparalysis | `0x03060100` | +8 | -15 | +20 | -15 | -1 | +1 |
| 8 | Sol Atomizer | `0x03030000` | +18 | +18 | -15 | -20 | +1 | +1 |
| 9 | Moon Atomizer | `0x03040000` | -15 | -20 | +18 | +18 | +1 | +1 |
| 10 | Star Atomizer | `0x03050000` | +3 | +4 | +3 | +4 | +2 | +3 |
