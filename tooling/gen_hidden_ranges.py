"""Regenerate HIDDEN_RANGES for scripts/skillbook.py.

Run with Python 3.12 (unicodedata 15.0.0). The table only ever grows: when moving to a newer Unicode,
union the new output with the old table and bump the rules version in skillbook.py."""
import unicodedata, sys
assert unicodedata.unidata_version == "15.0.0", unicodedata.unidata_version
extras = [(0x034F,0x034F),(0x115F,0x1160),(0x17B4,0x17B5),(0x180B,0x180D),(0x180F,0x180F),(0x2065,0x2065),
          (0x3164,0x3164),(0xFE00,0xFE0F),(0xFFA0,0xFFA0),(0xFFF0,0xFFF8),(0xE0000,0xE0FFF)]
s=set()
for cp in range(0x110000):
    if 0xD800<=cp<=0xDFFF: continue
    if unicodedata.category(chr(cp)) in ("Cc","Cf","Zl","Zp"): s.add(cp)
for a,b in extras: s.update(range(a,b+1))
s.discard(0x09); s.discard(0x0A)  # TAB, LF allowed; CR handled by CRLF rule
r=[]; 
for cp in sorted(s):
    if r and r[-1][1]==cp-1: r[-1][1]=cp
    else: r.append([cp,cp])
print("HIDDEN_RANGES = (  # Cc|Cf|Zl|Zp @ Unicode 15.0.0 + Default_Ignorable extras; TAB/LF removed; CR per CRLF rule")
line="   "
for a,b in r:
    item=f" (0x{a:04X}, 0x{b:04X}),"
    if len(line)+len(item)>100: print(line); line="   "
    line+=item
print(line); print(")")
print("# ranges:",len(r),"code points:",len(s), file=sys.stderr)
