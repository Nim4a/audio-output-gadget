import re, os

INI = os.path.join(os.environ['LOCALAPPDATA'], 'Microsoft', 'Windows Sidebar', 'Settings.ini')
txt = open(INI, 'rb').read().decode('utf-16')

# 1) remove Section 28 block
txt = re.sub(r'\[Section 28\][^\[]*', '', txt)
# 2) remove Root entry pointing to 28
txt = re.sub(r'Section\d+="28"\r*\n*', '', txt)
# 3) keep [Hashes] entries (harmless cache)
open(INI, 'wb').write(txt.encode('utf-16'))
print("Section 28 removed;", "[Section 28]" not in txt)
