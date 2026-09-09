import re, os

INI = os.path.join(os.environ['LOCALAPPDATA'], 'Microsoft', 'Windows Sidebar', 'Settings.ini')
txt = open(INI, 'rb').read().decode('utf-16')

# remove any AudioSwitch.gadget section we added, re-add for AudioOutput.gadget
txt = re.sub(r'\[Section \d+\][^\[]*?AudioSwitch\.gadget[^\[]*', '', txt)
txt = re.sub(r'Section\d+="28"\r*\n*', '', txt)

used = set(int(m) for m in re.findall(r'\[Section (\d+)\]', txt))
sec_no = max(used) + 1 if used else 0
root = {int(a): int(b) for a, b in re.findall(r'Section(\d+)="(\d+)"', txt)}
ridx = max(root) + 1 if root else 0

BS = chr(92)
gadget_path = "C:" + BS + "Users" + BS + "nima" + BS + "AppData" + BS + "Local" + BS + \
              "Microsoft" + BS + "Windows Sidebar" + BS + "Gadgets" + BS + "AudioOutput.gadget"
enc = gadget_path.replace(BS, '%5C').replace(' ', '%20')

m = list(re.finditer(r'Section\d+="\d+"', txt))[-1]
txt = txt[:m.end()] + '\nSection' + str(ridx) + '="' + str(sec_no) + '"' + txt[m.end():]

txt = txt.rstrip('\r\n') + '\n\n[Section ' + str(sec_no) + ']\n' + \
      'PrivateSetting_GadgetName="' + enc + '"\n' + \
      'PrivateSetting_GadgetDropLocationX="1920"\n' + \
      'PrivateSetting_GadgetDropLocationY="558"\n' + \
      'PrivateSetting_GadgetSize="small"\n\n'

open(INI, 'wb').write(txt.encode('utf-16'))
print("registered AudioOutput.gadget as Section", sec_no)
