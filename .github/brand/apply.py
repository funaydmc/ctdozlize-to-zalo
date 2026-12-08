from pathlib import Path
from PIL import Image, ImageDraw
im = Image.open(".github/brand/zalo.ico").convert("RGBA").resize((1024,1024))
ImageDraw.Draw(im).ellipse((660,20,1004,364),fill="#ed2439",outline="white",width=32)
im.save("src/assets/app_icon.png")
im.save("src/assets/app_icon.ico",sizes=[(n,n) for n in (16,24,32,48,64,128,256)])
def edit(file,a,b):
    p=Path(file)
    s=p.read_text()
    assert a in s,(file,a)
    p.write_text(s.replace(a,b))
for f in ['src/gui.rs','src/gui/modals.rs','src/gui/tray.rs','src/gui/windows_tray.rs']:
    edit(f,'"ctdozlite"','"Zalo Unofficial"')
edit('src/main.rs','with_title("ctdozlite")','with_title("Zalo Unofficial")')
edit('packaging/linux/ctdozlite.desktop','Name=ctdozlite','Name=Zalo Unofficial')
for key in ['CFBundleName','CFBundleDisplayName']:
    edit('packaging/macos/Info.plist',key+'</key>\n    <string>ctdozlite',key+'</key>\n    <string>Zalo Unofficial')
f='packaging/windows/installer.iss'
edit(f,'MyAppName "ctdozlite"','MyAppName "Zalo Unofficial"')
edit(f,'ctdoteam1110/ctdozlite','funaydmc/ctdozlize-to-zalo')
edit(f,'MyAppPublisher "ctdoteam1110"','MyAppPublisher "funaydmc"')
edit('src/gui/worker.rs','ctdoteam1110/ctdozlite','funaydmc/ctdozlize-to-zalo')
