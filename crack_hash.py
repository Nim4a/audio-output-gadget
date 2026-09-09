import hashlib, struct
pairs = [
 (r"C:\Users\nima\AppData\Local\Microsoft\Windows Sidebar\Gadgets\Sidebar7.gadget", "3EC85932-1606-7BF5-D7E6-C406CC43648C"),
 (r"C:\Program Files\Windows Sidebar\Gadgets\Clock.Gadget", "54956476-1140-E802-9110-1F87FFE6C40E"),
 (r"C:\Users\nima\AppData\Local\Microsoft\Windows Sidebar\Gadgets\Clipboarder.gadget", "BF28BFCD-24D2-DBEE-F868-DC9F93C4061A"),
 (r"C:\Users\nima\AppData\Local\Microsoft\Windows Sidebar\Gadgets\MyWeather.gadget", "EB3463B5-0C88-CE49-782B-EFF8DF6663CB"),
]
def guid_le(b):
    d1,d2,d3 = struct.unpack('<IHH', b[:8]); d4=b[8:16].hex().upper()
    return f"{d1:08X}-{d2:04X}-{d3:04X}-{d4[:4]}-{d4[4:]}"
def guid_be(b):
    return f"{b[:4].hex().upper()}-{b[4:6].hex().upper()}-{b[6:8].hex().upper()}-{b[8:12].hex().upper()}-{b[12:16].hex().upper()}"
B = chr(92)
def variants(p):
    pl = p.lower()
    pf = pl.replace(B,'/')
    pu = p.upper()
    return {
      'md5_ascii_lower': hashlib.md5(pl.encode('ascii','replace')).digest(),
      'md5_ascii_raw' : hashlib.md5(p.encode('ascii','replace')).digest(),
      'md5_utf16'     : hashlib.md5(p.encode('utf-16-le')).digest(),
      'md5_utf16_lower': hashlib.md5(pl.encode('utf-16-le')).digest(),
      'sha1_utf16'    : hashlib.sha1(p.encode('utf-16-le')).digest()[:16],
      'sha1_utf16_lower': hashlib.sha1(pl.encode('utf-16-le')).digest()[:16],
      'sha256_utf16'  : hashlib.sha256(p.encode('utf-16-le')).digest()[:16],
      'md5_pf_lower'  : hashlib.md5(pf.encode('ascii','replace')).digest(),
      'md5_utf16_pf'  : hashlib.md5(pf.encode('utf-16-le')).digest(),
    }
p0,h0 = pairs[0]
for name, dg in variants(p0).items():
    for gname, gf in (('LE',guid_le),('BE',guid_be)):
        if gf(dg)==h0: print("MATCH ALL?", name, gname)
# exhaustive check across all pairs
for name in variants(p0).keys():
    for gname, gf in (('LE',guid_le),('BE',guid_be)):
        if all(gf(variants(p)[name])==h for p,h in pairs):
            print("*** CONFIRMED ALGO:", name, gname)
print("samples for", pairs[1][1])
for name, dg in variants(pairs[1][0]).items():
    print(f"{name:18s} LE={guid_le(dg)}")
