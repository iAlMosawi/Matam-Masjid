import base64, sys
site = sys.argv[1]; out = sys.argv[2]
b = lambda p: base64.b64encode(open(p, 'rb').read()).decode()
icon = b('/home/claude/repo/MatamMaps/Assets.xcassets/AppIcon.appiconset/AppIcon.png')
s = {i: b(f'{site}/assets/shot-{i}.png') for i in (1, 2, 3, 4, 5)}
CSS = """*{margin:0;padding:0;box-sizing:border-box}
body{overflow:hidden;font-family:"Noto Kufi Arabic";color:#fff;position:relative;
background:radial-gradient(60% 90% at 50% 45%,#22355A 0%,#0F1A2E 50%,#070C16 100%)}
.ph{position:absolute;border-radius:6%/2.8%;box-shadow:0 30px 80px rgba(0,0,0,.6)}
.safe{position:absolute;display:flex;align-items:center;justify-content:center;flex-direction:column;text-align:center}
.safe img{box-shadow:0 16px 40px rgba(0,0,0,.5)}
h1{font-weight:800;line-height:1.15}
h2{font-weight:700;color:#E2C98F;line-height:1.3}
.glow{position:absolute;border-radius:50%;background:radial-gradient(closest-side,rgba(45,212,191,.18),transparent)}
.dbg{outline:3px dashed #f0f}
"""
def header(dbg):
    # 1920x823 css @2x = 3840x1646. Safe area 823x330.5 at (548.5,246.5)
    return f"""<!DOCTYPE html><html lang="ar" dir="ltr"><head><meta charset="utf-8"><style>{CSS}
body{{width:1920px;height:823px}}</style></head><body>
<div class="glow" style="left:560px;top:60px;width:800px;height:700px"></div>
<img class="ph" src="data:image/png;base64,{s[2]}" style="left:-60px;top:120px;height:760px;transform:rotate(-7deg)">
<img class="ph" src="data:image/png;base64,{s[3]}" style="left:175px;top:200px;height:760px;transform:rotate(5deg);opacity:.95">
<img class="ph" src="data:image/png;base64,{s[4]}" style="right:175px;top:200px;height:760px;transform:rotate(-5deg);opacity:.95">
<img class="ph" src="data:image/png;base64,{s[1]}" style="right:-60px;top:120px;height:760px;transform:rotate(7deg)">
<div dir="rtl" class="safe{' dbg' if dbg else ''}" style="left:548.5px;top:246.5px;width:823px;height:330.5px;gap:14px">
<img src="data:image/png;base64,{icon}" style="width:118px;height:118px;border-radius:27px">
<h1 style="font-size:64px">لوكيشن المآتم</h1><h2 style="font-size:34px">دليل مآتم البحرين وطريقك إليها</h2></div>
</body></html>"""
def search(dbg):
    # 1920x1280 css @2x = 3840x2560. Safe area 1084x515 at (418,382.5)
    return f"""<!DOCTYPE html><html lang="ar" dir="ltr"><head><meta charset="utf-8"><style>{CSS}
body{{width:1920px;height:1280px}}</style></head><body>
<div class="glow" style="left:360px;top:200px;width:1200px;height:900px"></div>
<img class="ph" src="data:image/png;base64,{s[2]}" style="left:-30px;top:330px;height:900px;transform:rotate(-6deg);opacity:.9">
<img class="ph" src="data:image/png;base64,{s[1]}" style="right:-30px;top:330px;height:900px;transform:rotate(6deg);opacity:.9">
<div dir="rtl" class="safe{' dbg' if dbg else ''}" style="left:418px;top:382.5px;width:1084px;height:515px;gap:18px">
<img src="data:image/png;base64,{icon}" style="width:150px;height:150px;border-radius:34px">
<h1 style="font-size:84px">كل مآتم البحرين</h1><h2 style="font-size:46px">ابحث، شاهد الطريق، وابدأ القيادة</h2>
<p style="font-size:26px;color:#AEB9CE;font-weight:500">أكثر من 500 مأتم في 71 منطقة</p></div>
</body></html>"""
for n, f in (('product-page-header', header), ('search-results', search)):
    open(f'{out}/{n}.html', 'w').write(f(False)); open(f'{out}/{n}-safe.html', 'w').write(f(True))
