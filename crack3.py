import hashlib, struct, os, re

GAD = os.path.join(os.environ['LOCALAPPDATA'], 'Microsoft', 'Windows Sidebar', 'Gadgets')
targets = {
 "1327_autoshutdown_gadgetsrevived.com.gadget": "C9EA3F23-7709-F51E-B86D-2BB4E26970C9",
 "AutoShutdownRst25(2).gadget":                 "C9EA3F23-7709-F51E-B86D-2BB4E26970C9",
 "Sidebar7.gadget":  "3EC85932-1606-7BF5-D7E6-C406CC43648C",
 "MyWeather.gadget": "EB3463B5-0C88-CE49-782B-EFF8DF6663CB",
}

def guid_le(b):
    d1,d2,d3 = struct.unpack('<IHH', b[:8]); d4 = b[8:16].hex().upper()
    return f"{d1:08X}-{d2:04X}-{d3:04X}-{d4[:4]}-{d4[4:]}"
def guid_be(b):
    return f"{b[:4].hex().upper()}-{b[4:6].hex().upper()}-{b[6:8].hex().upper()}-{b[8:12].hex().upper()}-{b[12:16].hex().upper()}"

def try_bytes(b, want, label, hits):
    for alg in ('md5','sha1','sha256','sha512'):
        h = hashlib.new(alg, b).digest()
        if guid_le(h)==want: hits.add((label, alg, 'LE'))
        if guid_be(h)==want: hits.add((label, alg, 'BE'))

folder = os.path.join(GAD, "1327_autoshutdown_gadgetsrevived.com.gadget")
want = targets["1327_autoshutdown_gadgetsrevived.com.gadget"]
hits = set()
# hash every single file (raw bytes), also filename+bytes combos
for root, dirs, files in os.walk(folder):
    for f in files:
        full = os.path.join(root, f)
        rel  = os.path.relpath(full, folder).replace('\\','/')
        b = open(full,'rb').read()
        try_bytes(b, want, "file:"+rel, hits)
        try_bytes(rel.encode()+b, want, "name+file:"+rel, hits)
        try_bytes(rel.lower().encode()+b, want, "lowername+file:"+rel, hits)
# concatenated all files sorted by rel path
concat = b''
for root, dirs, files in os.walk(folder):
    for f in sorted(files):
        concat += open(os.path.join(root,f),'rb').read()
try_bytes(concat, want, "concat-all", hits)
# gadget.xml only
gx = open(os.path.join(folder,'gadget.xml'),'rb').read()
try_bytes(gx, want, "gadget.xml", hits)
try_bytes(gx.decode('utf-8-sig').encode('utf-8'), want, "gadget.xml-nobom", hits)
try_bytes(gx.decode('utf-8-sig').encode('utf-16-le'), want, "gadget.xml-utf16", hits)

if hits:
    for h in sorted(hits): print("MATCH:", h)
else:
    print("no file-hash match in", folder)
