#!/usr/bin/env python3
"""PRS decompressor - ported from newserv src/Compression.cc"""
import struct
import sys


def prs_decompress(data: bytes) -> bytes:
    out = bytearray()
    i = 0
    ctrl = 0
    ctrl_bits = 0

    def read_ctrl_bit():
        nonlocal ctrl, ctrl_bits, i
        if ctrl_bits == 0:
            ctrl = data[i]
            i += 1
            ctrl_bits = 8
        bit = ctrl & 1
        ctrl >>= 1
        ctrl_bits -= 1
        return bit

    while i < len(data):
        if read_ctrl_bit():
            # literal
            out.append(data[i])
            i += 1
        else:
            if read_ctrl_bit():
                # long backref
                lo = data[i]; i += 1
                hi = data[i]; i += 1
                a = lo | (hi << 8)
                # offset: sign-extended 13-bit
                offset = (a >> 3)
                if offset & 0x1000:
                    offset |= ~0x1FFF  # make negative
                else:
                    offset |= ~0x1FFF  # in newserv, always OR ~0x1FFF
                # actually per code: offset = (a >> 3) | (~0x1FFF);  makes it negative
                # size
                sz3 = a & 7
                if offset == (~0x1FFF):
                    # stop
                    break
                if sz3 == 0:
                    count = data[i] + 1; i += 1
                else:
                    count = sz3 + 2
            else:
                # short backref
                c1 = read_ctrl_bit()
                c0 = read_ctrl_bit()
                count = ((c1 << 1) | c0) + 2
                off_byte = data[i]; i += 1
                offset = off_byte | (~0xFF)  # sign-extend as -256..-1

            # copy byte-by-byte
            read_pos = len(out) + offset
            if read_pos < 0 or read_pos >= len(out):
                raise ValueError(f"bad backref offset at input pos {i}: read_pos={read_pos}")
            for _ in range(count):
                out.append(out[read_pos])
                read_pos += 1
    return bytes(out)


if __name__ == "__main__":
    with open(sys.argv[1], "rb") as f:
        raw = f.read()
    d = prs_decompress(raw)
    with open(sys.argv[2], "wb") as f:
        f.write(d)
    print(f"Decompressed {len(raw)} -> {len(d)} bytes")
