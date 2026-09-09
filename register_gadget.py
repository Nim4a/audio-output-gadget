import os, re, shutil, sys

INI = os.path.join(os.environ['LOCALAPPDATA'], 'Microsoft', 'Windows Sidebar', 'Settings.ini')
BAK = r"C:\Users\nima\AudioSwitchGadget\Settings_backup.ini"
shutil.copy2(INI, BAK)

txt = open(INI, 'rb').read().decode('utf-16')
# normalize newlines for processing, keep original style markers
txt = txt.replace('\r\r\n', '\n').replace('\r\n', '\n')

# collect used section numbers
used = set(int(m) for m in re.findall(r'\[Section (\d+)\]', txt))
sec_no = max(used) + 1 if used else 0
# root entries
root_secs = re.findall(r'Section(\d+)="(\d+)"', txt)
root_map = {int(a): int(b) for a, b in root_secs}
root_idx = max(root_map) + 1 if root_map else 0

gadget_path = r"C:\Users\nima\AppData\Local\Microsoft\Windows Sidebar\Gadgets\AudioOutput.gadget"
enc = gadget_path.replace('\\', '%5C').replace(' ', '%20')

# 1) add to [Root]: Section<root_idx>="<sec_no>"
root_m = re.search(r'(\[Root\][^\[]*)', txt)
root_body = root_m.group(1)
new_root_body = root_body.rstrip('\n') + f'\nSection{root_idx}="{sec_no}"\n\n'
txt = txt[:root_m.start(1)] + new_root_body + txt[root_m.end(1):]

# 2) append [Section sec_no] at end
txt = txt.rstrip('\n') + f'\n\n[Section {sec_no}]\nPrivateSetting_GadgetName="{enc}"\nPrivateSetting_GadgetDropLocationX="150"\nPrivateSetting_GadgetDropLocationY="100"\nPrivateSetting_GadgetSize="small"\n'

# write back as UTF-16LE with BOM (original format: \r\r\n weirdness -> use \r\n)
txt = txt.replace('\n', '\r\r\n')
open(INI, 'wb').write(txt.encode('utf-16'))
print(f"added Section {sec_no} under Root Section{root_idx}; backup at {BAK}")
print("used:", sorted(used), "new:", sec_no, "root idx:", root_idx)
