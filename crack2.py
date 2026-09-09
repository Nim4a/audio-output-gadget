import hashlib, struct, itertools

# Two DIFFERENT folders, SAME hash GUID -> deterministic from gadget.xml content:
#   C:\Users\nima\AppData\Local\Microsoft\Windows Sidebar\Gadgets\1327_autoshutdown_gadgetsrevived.com.gadget -> C9EA3F23-7709-F51E-B86D-2BB4E26970C9
#   ...\AutoShutdownRst25(2).gadget -> same C9EA3F23...
# gadget.xml (both): name="AutoShutdown Restyled" namespace="Geo_kor, Yvan (Iv@n)" version="2.5"

TARGETS = {
 "autoshutdown": ("AutoShutdown Restyled", "Geo_kor, Yvan (Iv@n)", "2.5",
                  "C9EA3F23-7709-F51E-B86D-2BB4E26970C9"),
}

def guid_le(b):
    d1,d2,d3 = struct.unpack('<IHH', b[:8]); d4 = b[8:16].hex().upper()
    return f"{d1:08X}-{d2:04X}-{d3:04X}-{d4[:4]}-{d4[4:]}"
def guid_be(b):
    return f"{b[:4].hex().upper()}-{b[4:6].hex().upper()}-{b[6:8].hex().upper()}-{b[8:12].hex().upper()}-{b[12:16].hex().upper()}"

def hashes(s):
    a = s.encode('utf-8', 'replace')
    w = s.encode('utf-16-le')
    r = {}
    r['md5_utf8']      = hashlib.md5(a).digest()
    r['md5_utf16']     = hashlib.md5(w).digest()
    r['sha1_utf8']     = hashlib.sha1(a).digest()[:16]
    r['sha1_utf16']    = hashlib.sha1(w).digest()[:16]
    r['sha256_utf8']   = hashlib.sha256(a).digest()[:16]
    r['sha256_utf16']  = hashlib.sha256(w).digest()[:16]
    r['md5_utf16le_n'] = hashlib.md5(s.encode('utf-16')).digest()      # with BOM
    return r

name, ns, ver, want = TARGETS["autoshutdown"]
cands = [
    name, ns, name+ver, name+"|"+ver, name.lower(), ns.lower(),
    name+" "+ver, name+"/"+ver, ns+"/"+name, "AutoShutdownRestyled",
    name+" "+ns, name.lower()+" "+ver.lower(),
]
found = False
for s in cands:
    for hn, dg in hashes(s).items():
        for gn, gf in (("LE", guid_le), ("BE", guid_be)):
            if gf(dg) == want:
                print("*** MATCH:", repr(s), hn)
                found = True
if not found:
    print("no match yet; sample outputs for eyeball:")
    for hn, dg in hashes(name).items():
        print(f"{hn:14s} LE={guid_le(dg)}  BE={guid_be(dg)}")
    print("want:", want)
