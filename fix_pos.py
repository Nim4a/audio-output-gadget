import re, os

INI = os.path.join(os.environ['LOCALAPPDATA'], 'Microsoft', 'Windows Sidebar', 'Settings.ini')
txt = open(INI, 'rb').read().decode('utf-16')
# fix the AudioOutput section's drop location: bring on-screen
m = re.search(r'(\[Section \d+\][^\[]*?AudioOutput[^\[]*)', txt)
print("before:", m.group(1)[:250] if m else "not found")
txt = txt.replace('PrivateSetting_GadgetDropLocationX="2160"', 'PrivateSetting_GadgetDropLocationX="1750"')
txt = txt.replace('PrivateSetting_GadgetDropLocationY="700"', 'PrivateSetting_GadgetDropLocationY="300"')
open(INI, 'wb').write(txt.encode('utf-16'))
print("fixed to 1750,300")
