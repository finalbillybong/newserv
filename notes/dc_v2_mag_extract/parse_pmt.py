#!/usr/bin/env python3
"""Parse decompressed ItemPMT-pc-v2.bin (shared with DC V2) and
ItemMagEdit-pc-v2.bin to extract mag feeding tables and evolution numbers."""
import struct
import json

PMT = open("/tmp/ItemPMT-pc-v2.bin", "rb").read()
MAGEDIT = open("/tmp/ItemMagEdit-pc-v2.bin", "rb").read()

# ---------- ItemPMT ----------
def u32le(data, off): return struct.unpack_from("<I", data, off)[0]
def u16le(data, off): return struct.unpack_from("<H", data, off)[0]
def u8(data, off): return data[off]
def s8(data, off):
    v = data[off]
    return v - 256 if v >= 128 else v

# Offset table offset is at (file_size - 0x10)
ot_off = u32le(PMT, len(PMT) - 0x10)
print(f"# PMT offset table at 0x{ot_off:X}")

# TableOffsetsV1V2 layout (0x44 bytes)
offsets = {
    'unknown_a0': u32le(PMT, ot_off + 0x00),
    'weapon_table': u32le(PMT, ot_off + 0x04),
    'armor_table': u32le(PMT, ot_off + 0x08),
    'unit_table': u32le(PMT, ot_off + 0x0C),
    'tool_table': u32le(PMT, ot_off + 0x10),
    'mag_table': u32le(PMT, ot_off + 0x14),
    'v1_replacement_table': u32le(PMT, ot_off + 0x18),
    'photon_color_table': u32le(PMT, ot_off + 0x1C),
    'weapon_range_table': u32le(PMT, ot_off + 0x20),
    'weapon_sale_divisor_table': u32le(PMT, ot_off + 0x24),
    'sale_divisor_table': u32le(PMT, ot_off + 0x28),
    'mag_feed_table': u32le(PMT, ot_off + 0x2C),
    'star_value_table': u32le(PMT, ot_off + 0x30),
    'unknown_a1': u32le(PMT, ot_off + 0x34),
    'special_data_table': u32le(PMT, ot_off + 0x38),
    'stat_boost_table': u32le(PMT, ot_off + 0x3C),
    'shield_effect_table': u32le(PMT, ot_off + 0x40),
}
print("# PMT offsets:")
for k, v in offsets.items():
    print(f"#   {k}: 0x{v:X}")

# Parse mag_table: ArrayRefT = {count u32, offset u32}
mag_count = u32le(PMT, offsets['mag_table'] + 0x00)
mag_off = u32le(PMT, offsets['mag_table'] + 0x04)
print(f"# mag count: {mag_count} (0x{mag_count:X}), mag data at 0x{mag_off:X}")

# Parse MagV2 structs (0x14 bytes each)
mags = []
for i in range(mag_count):
    o = mag_off + i * 0x14
    mag = {
        'index': i,
        'id': u32le(PMT, o + 0x00),
        'feed_table': u16le(PMT, o + 0x04),
        'photon_blast': u8(PMT, o + 0x06),
        'activation': u8(PMT, o + 0x07),
        'on_pb_full': u8(PMT, o + 0x08),
        'on_low_hp': u8(PMT, o + 0x09),
        'on_death': u8(PMT, o + 0x0A),
        'on_boss': u8(PMT, o + 0x0B),
        'on_pb_full_flag': u8(PMT, o + 0x0C),
        'on_low_hp_flag': u8(PMT, o + 0x0D),
        'on_death_flag': u8(PMT, o + 0x0E),
        'on_boss_flag': u8(PMT, o + 0x0F),
        'class_flags': u16le(PMT, o + 0x10),
    }
    mags.append(mag)

# Parse mag feed table: offsets[8] -> MagFeedResultsList (11 * 8 bytes)
feed_offsets = [u32le(PMT, offsets['mag_feed_table'] + i*4) for i in range(8)]
print(f"# feed_offsets: {[hex(o) for o in feed_offsets]}")

FEED_ITEMS = [
    "Monomate", "Dimate", "Trimate",
    "Monofluid", "Difluid", "Trifluid",
    "Antidote", "Antiparalysis",
    "Sol Atomizer", "Moon Atomizer", "Star Atomizer",
]

feed_tables = []
for t in range(8):
    base = feed_offsets[t]
    table = []
    for i in range(11):
        o = base + i * 8
        entry = {
            'item': FEED_ITEMS[i],
            'def': s8(PMT, o + 0),
            'pow': s8(PMT, o + 1),
            'dex': s8(PMT, o + 2),
            'mind': s8(PMT, o + 3),
            'iq': s8(PMT, o + 4),
            'synchro': s8(PMT, o + 5),
        }
        table.append(entry)
    feed_tables.append(table)

# ---------- ItemMagEdit (evolution table) ----------
eot_off = u32le(MAGEDIT, len(MAGEDIT) - 0x10)
print(f"# MagEdit offset table at 0x{eot_off:X}")
# TableOffsets for v2:
# 0x00 motion_tables, 0x04 unknown_a2, 0x08 unknown_a3,
# 0x0C unknown_a4, 0x10 color_table, 0x14 evolution_number
evolution_number_off = u32le(MAGEDIT, eot_off + 0x14)
print(f"# evolution_number at 0x{evolution_number_off:X}")
evolution_numbers = []
for i in range(mag_count):
    evolution_numbers.append(MAGEDIT[evolution_number_off + i])

# ---------- Dump ----------
print("\n=== MAG LIST ===")
print("idx  id    feed  class_flags  evo  pb  act  on_pb on_lhp on_dth on_boss")
for mag, en in zip(mags, evolution_numbers):
    print(f"0x{mag['index']:02X}  {mag['id']:5d}  {mag['feed_table']:3d}    0x{mag['class_flags']:04X}       {en}   {mag['photon_blast']:3d} {mag['activation']:3d}  "
          f"{mag['on_pb_full']:3d}   {mag['on_low_hp']:3d}    {mag['on_death']:3d}    {mag['on_boss']:3d}")

print("\n=== FEED TABLES ===")
for t, table in enumerate(feed_tables):
    print(f"\n--- Feed Table {t} ---")
    print("Item             DEF  POW  DEX  MIND  IQ  SYNC")
    for e in table:
        print(f"{e['item']:<16} {e['def']:>3d}  {e['pow']:>3d}  {e['dex']:>3d}  {e['mind']:>4d}  {e['iq']:>3d}  {e['synchro']:>4d}")

# Save JSON
out = {
    'mag_count': mag_count,
    'mags': mags,
    'evolution_numbers': evolution_numbers,
    'feed_tables': feed_tables,
}
with open('/tmp/dc_v2_mag_data.json', 'w') as f:
    json.dump(out, f, indent=2)
print("\nSaved /tmp/dc_v2_mag_data.json")
