"""Build App Store screenshot pages (440x956 pt, rendered at 3x = 1320x2868) recreating the app's UI."""
import base64, json, re, sys
from collections import Counter

repo, out = sys.argv[1], sys.argv[2]
data = json.load(open(f"{repo}/MatamMaps/majalis.json"))
icon = base64.b64encode(open(f"{repo}/MatamMaps/Assets.xcassets/AppIcon.appiconset/AppIcon.png", "rb").read()).decode()
W = re.compile("نس[اآ]ء|نسائ|نسوي|نسوان")
def women(m): return bool(W.search(m["type"])) or (bool(W.search(m["name"])) and "رجال" not in m["name"])
areas = Counter(m["area"] for m in data).most_common()

THEME = {
 "dark": dict(bg="#0B1220", surface="#151E30", line="#2A3550", text="#EEF2F8", muted="#8F9BB3", gold="#E2C98F", action="#2DD4BF", on="#042F2E", women="#C4B5FD", field="#1C2638", land="#1A2335", water="#0C1A2C", road="#2B3852", road2="#3A4A68", block="#202B40"),
 "light": dict(bg="#F4F6FA", surface="#FFFFFF", line="#DCE2EC", text="#0B1220", muted="#5B6578", gold="#8A6D1F", action="#0F766E", on="#FFFFFF", women="#6D28D9", field="#E6EAF1", land="#EEF0EC", water="#BFD9F2", road="#FFFFFF", road2="#F6D58E", block="#E2E5E0"),
}

I = {  # simple SF-symbol-like glyphs
 "search": '<svg viewBox="0 0 24 24" width="18" height="18"><circle cx="10.5" cy="10.5" r="6.5" fill="none" stroke="currentColor" stroke-width="2.2"/><path d="M15.5 15.5 21 21" stroke="currentColor" stroke-width="2.4" stroke-linecap="round"/></svg>',
 "plus": '<svg viewBox="0 0 24 24" width="22" height="22"><path d="M12 4v16M4 12h16" stroke="currentColor" stroke-width="2.4" stroke-linecap="round"/></svg>',
 "half": '<svg viewBox="0 0 24 24" width="22" height="22"><circle cx="12" cy="12" r="9" fill="none" stroke="currentColor" stroke-width="2"/><path d="M12 3a9 9 0 0 1 0 18z" fill="currentColor"/></svg>',
 "share": '<svg viewBox="0 0 24 24" width="20" height="20"><path d="M12 3v12M7.5 7.5 12 3l4.5 4.5" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/><path d="M8 10H6a1 1 0 0 0-1 1v9a1 1 0 0 0 1 1h12a1 1 0 0 0 1-1v-9a1 1 0 0 0-1-1h-2" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"/></svg>',
 "man": '<svg viewBox="0 0 24 24" width="22" height="22"><circle cx="12" cy="4.5" r="2.5" fill="currentColor"/><path d="M9 8.5h6a1.5 1.5 0 0 1 1.5 1.5v5h-2v7h-5v-7h-2v-5A1.5 1.5 0 0 1 9 8.5z" fill="currentColor"/></svg>',
 "woman": '<svg viewBox="0 0 24 24" width="22" height="22"><circle cx="12" cy="4.5" r="2.5" fill="currentColor"/><path d="M9.5 8.5h5l3 9h-3v4.5h-5V17.5h-3z" fill="currentColor"/></svg>',
 "pin": '<svg viewBox="0 0 24 24" width="15" height="15"><path d="M12 2a6 6 0 0 1 6 6c0 4.5-6 12-6 12S6 12.5 6 8a6 6 0 0 1 6-6z" fill="currentColor"/><circle cx="12" cy="8" r="2.2" fill="var(--surface)"/></svg>',
 "car": '<svg viewBox="0 0 24 24" width="20" height="20"><path d="M5 11l1.6-4.2A2 2 0 0 1 8.5 5.5h7a2 2 0 0 1 1.9 1.3L19 11a2 2 0 0 1 2 2v4h-2v2h-3v-2H8v2H5v-2H3v-4a2 2 0 0 1 2-2zm2.2 0h9.6l-1.2-3.5h-7.2zM6.5 15a1.3 1.3 0 1 0 0-2.6 1.3 1.3 0 0 0 0 2.6zm11 0a1.3 1.3 0 1 0 0-2.6 1.3 1.3 0 0 0 0 2.6z" fill="currentColor"/></svg>',
 "loc": '<svg viewBox="0 0 24 24" width="20" height="20"><path d="M21 3 3 10.5l7.5 3 3 7.5z" fill="currentColor"/></svg>',
 "x": '<svg viewBox="0 0 24 24" width="16" height="16"><path d="M6 6l12 12M18 6 6 18" stroke="currentColor" stroke-width="2.4" stroke-linecap="round"/></svg>',
 "back": '<svg viewBox="0 0 24 24" width="24" height="24"><path d="M9 4l8 8-8 8" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/></svg>',
 "warn": '<svg viewBox="0 0 24 24" width="18" height="18"><circle cx="12" cy="12" r="9" fill="none" stroke="currentColor" stroke-width="2"/><path d="M12 7v6" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"/><circle cx="12" cy="16.5" r="1.3" fill="currentColor"/></svg>',
 "status": '<svg viewBox="0 0 70 14" width="70" height="14"><g fill="currentColor"><rect x="0" y="9" width="3" height="4" rx="1"/><rect x="5" y="6" width="3" height="7" rx="1"/><rect x="10" y="3" width="3" height="10" rx="1"/><rect x="15" y="0" width="3" height="13" rx="1"/><path d="M30 4.5a10 10 0 0 1 13 0l-1.6 1.7a7.6 7.6 0 0 0-9.8 0zM33 7.7a5.6 5.6 0 0 1 7 0L36.5 11.5z"/><rect x="47" y="1" width="20" height="11" rx="3" fill="none" stroke="currentColor" stroke-width="1.2" opacity=".5"/><rect x="49" y="3" width="16" height="7" rx="1.5"/><rect x="68" y="4.5" width="1.6" height="4" rx=".8" opacity=".5"/></g></svg>',
}

def css(t):
    v = THEME[t]
    return ":root{" + ";".join(f"--{k}:{c}" for k, c in v.items()) + "}"

BASE = """
*{box-sizing:border-box;margin:0;padding:0}
html,body{width:440px;height:956px;overflow:hidden}
body{font-family:"Noto Sans Arabic",sans-serif;direction:rtl;color:#fff;position:relative;
 background:radial-gradient(120% 70% at 50% 0%,#1E2B45 0%,#0B1220 60%,#070C16 100%)}
.hd{position:absolute;top:50px;left:22px;right:22px;text-align:center}
.hd h1{font-family:"Noto Kufi Arabic";font-weight:800;font-size:45px;line-height:1.28;color:#fff;letter-spacing:0}
.hd h1 em{font-style:normal;color:#E2C98F}
.hd p{font-family:"Noto Kufi Arabic";font-weight:500;font-size:18px;color:#AEB9CE;margin-top:8px}
.phone{position:absolute;top:262px;left:50%;width:372px;height:806px;margin-left:-186px;border-radius:58px;
 background:#05080F;padding:11px;box-shadow:0 0 0 2px #3A4660,0 30px 80px rgba(0,0,0,.6)}
.scr{width:350px;height:784px;border-radius:47px;overflow:hidden;position:relative;background:var(--bg);color:var(--text)}
.ui{width:393px;height:880px;transform:scale(.8906);transform-origin:top right;position:absolute;top:0;right:0}
.island{position:absolute;top:11px;left:50%;margin-left:-62px;width:124px;height:36px;border-radius:20px;background:#000;z-index:9}
.sb{height:54px;display:flex;justify-content:space-between;align-items:center;padding:6px 34px 0;font-weight:700;font-size:17px;direction:ltr;font-family:-apple-system,"Noto Sans",sans-serif}
.tb{height:44px;display:flex;justify-content:space-between;align-items:center;padding:0 16px;color:var(--gold)}
.tb .c{font-weight:700;font-size:17px;color:var(--text)}
.lt{font-weight:800;font-size:32px;padding:2px 20px 8px;line-height:1.35}
.sf{margin:0 16px 12px;height:38px;border-radius:11px;background:var(--field);display:flex;align-items:center;gap:7px;padding:0 9px;color:var(--muted);font-size:16.5px}
.sf b{color:var(--text);font-weight:400}
.sf .cur{width:2px;height:20px;background:var(--gold);margin-inline-start:-6px}
.pad{padding:0 20px}
.mut{color:var(--muted);font-size:16px;line-height:1.6}
.h{font-weight:700;font-size:17px;margin:16px 0 10px}
.grid{display:grid;grid-template-columns:repeat(3,1fr);gap:8px}
.area{background:var(--surface);border:1px solid var(--line);border-radius:16px;min-height:64px;padding:9px 12px;display:flex;flex-direction:column;justify-content:center}
.area b{font-size:15px;font-weight:600;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.area span{font-size:12px;color:var(--muted)}
.more{height:44px;display:flex;align-items:center;justify-content:center;color:var(--gold);font-size:17px}
.sug{height:52px;border:1.5px dashed var(--line);border-radius:16px;display:flex;align-items:center;justify-content:center;gap:8px;font-size:17px;margin-top:8px}
.sug svg{color:var(--gold)}
.row{display:flex;align-items:center;gap:12px;background:var(--surface);border:1px solid var(--line);border-radius:18px;padding:12px 14px;margin-bottom:10px}
.ti{width:40px;height:40px;border-radius:12px;background:var(--field);display:flex;align-items:center;justify-content:center;color:var(--gold);flex:none}
.ti.w{color:var(--women)}
.rt{flex:1;min-width:0}
.rt b{display:block;font-size:15.5px;font-weight:600;line-height:1.45;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.rt span{font-size:13px;color:var(--muted)}
.sh{color:var(--gold);width:30px;display:flex;justify-content:center;flex:none}
.go{background:var(--action);color:var(--on);font-weight:700;font-size:15px;border-radius:12px;height:36px;padding:0 14px;display:flex;align-items:center;flex:none}
.seg{display:flex;background:var(--field);border-radius:9px;padding:2px;margin:12px 0 14px}
.seg div{flex:1;text-align:center;font-size:14px;height:30px;line-height:30px;border-radius:7px}
.seg .on{background:var(--surface);font-weight:700;box-shadow:0 2px 6px rgba(0,0,0,.25)}
.dim{position:absolute;inset:0;background:rgba(0,0,0,.45)}
.sheet{position:absolute;top:62px;left:0;right:0;bottom:0;background:var(--bg);border-radius:14px 14px 0 0;padding:28px 20px}
.grab{position:absolute;top:6px;left:50%;margin-left:-18px;width:36px;height:5px;border-radius:3px;background:var(--line)}
.sh1{font-weight:800;font-size:26px;line-height:1.4}
.close{width:44px;height:44px;border-radius:50%;background:var(--line);display:flex;align-items:center;justify-content:center;flex:none}
.chips{display:flex;gap:8px;margin-top:10px}
.chip{display:flex;align-items:center;gap:5px;font-size:14px;background:var(--surface);border:1px solid var(--line);border-radius:20px;height:32px;padding:0 12px}
.chip svg{color:var(--gold)}
.map{height:300px;border-radius:18px;overflow:hidden;margin-top:20px;position:relative}
.rl{display:flex;align-items:center;gap:8px;font-weight:700;font-size:17px;margin-top:16px}
.rl svg{color:var(--gold)}
.cta{height:56px;border-radius:18px;background:var(--action);color:var(--on);display:flex;align-items:center;justify-content:center;gap:8px;font-weight:700;font-size:17px;margin-top:18px}
.cap{text-align:center;font-size:13px;color:var(--muted);margin-top:8px}
.sec{height:52px;border-radius:18px;background:var(--surface);border:1px solid var(--line);display:flex;align-items:center;justify-content:center;gap:8px;font-size:17px;margin-top:16px}
.sec svg{color:var(--gold)}
.rep{display:flex;align-items:center;justify-content:center;gap:6px;color:var(--gold);font-size:16px;margin-top:16px}
.home{position:absolute;bottom:8px;left:50%;margin-left:-67px;width:134px;height:5px;border-radius:3px;background:var(--text);opacity:.85}
"""

def page(theme, h1, sub, body):
    return f"""<!DOCTYPE html><html lang="ar" dir="rtl"><head><meta charset="utf-8"><style>{BASE}{css(theme)}</style></head>
<body><div class="hd"><h1>{h1}</h1><p>{sub}</p></div>
<div class="phone"><div class="scr"><div class="island"></div><div class="ui">
<div class="sb"><span>9:41</span>{I['status']}</div>{body}<div class="home"></div></div></div></div></body></html>"""

def home_body():
    cells = "".join(f'<div class="area"><b>{a}</b><span>{n} مأتم</span></div>' for a, n in areas[:12])
    return f"""<div class="tb"><span>{I['half']}</span><span>{I['plus']}</span></div>
<div class="lt">لوكيشن المآتم</div>
<div class="sf">{I['search']}<span>ابحث عن المأتم هنا …</span></div>
<div class="pad"><p class="mut">ابحث عن المأتم، اعرف منطقته، واذهب إليه بضغطة.</p>
<div class="h">المناطق</div><div class="grid">{cells}</div>
<div class="more">كل المناطق ({len(areas)})</div>
<div class="sug">{I['plus']}<span>مأتم غير موجود؟ اقترحه</span></div></div>"""

def rows(items):
    out = ""
    for m in items:
        w = women(m)
        out += f"""<div class="row"><div class="ti{' w' if w else ''}">{I['woman'] if w else I['man']}</div>
<div class="rt"><b>{m['name']}</b><span>{m['area']} · {'نساء' if w else 'رجال'}</span></div>
<div class="sh">{I['share']}</div><div class="go">اذهب</div></div>"""
    return out

def search_body():
    res = [m for m in data if "الزهراء" in m["name"]][:7]
    return f"""<div class="tb"><span>{I['half']}</span><span>{I['plus']}</span></div>
<div class="lt" style="font-size:17px;text-align:center;padding:0 0 8px">لوكيشن المآتم</div>
<div class="sf"><span style="color:var(--muted)">{I['search']}</span><b>الزهرا</b><span class="cur"></span><span style="margin-inline-start:auto;color:var(--gold);font-size:16px">إلغاء</span></div>
<div class="pad">{rows(res)}</div>"""

def area_body():
    a = "سترة"
    all_ = [m for m in data if m["area"] == a]
    wm = [m for m in all_ if women(m)]
    pick = [m for m in all_ if not women(m)][:3] + wm[:2] + [m for m in all_ if not women(m)][3:5]
    return f"""<div class="tb"><span style="display:flex;align-items:center;gap:2px;font-size:17px">{I['back']}لوكيشن المآتم</span><span></span></div>
<div class="lt">{a}</div>
<div class="pad"><p class="mut">{len(all_)} مأتماً في {a}</p>
<div class="seg"><div class="on">الكل · {len(all_)}</div><div>رجال · {len(all_)-len(wm)}</div><div>نساء · {len(wm)}</div></div>
{rows(pick)}</div>"""

def mapsvg():
    # Stylised street map with a route from the user (blue dot) to the majlis (gold pin).
    roads = "".join(f'<path d="M{-20+i*55} -10 L{40+i*55} 320" stroke="var(--road)" stroke-width="5"/>' for i in range(9))
    roads += "".join(f'<path d="M-10 {20+i*48} L420 {-10+i*48}" stroke="var(--road)" stroke-width="5"/>' for i in range(8))
    blocks = "".join(f'<rect x="{8+(i%7)*55+((i//7)%2)*10}" y="{30+(i//7)*48}" width="30" height="22" rx="4" fill="var(--block)"/>' for i in range(42))
    return f"""<svg viewBox="0 0 353 300" width="100%" height="300" preserveAspectRatio="xMidYMid slice">
<rect width="353" height="300" fill="var(--land)"/>{blocks}{roads}
<path d="M250 -10 C 270 80, 310 120, 360 140 L360 -10Z" fill="var(--water)"/>
<path d="M-10 250 C 60 220, 140 260, 200 320 L-10 320Z" fill="var(--water)"/>
<path d="M-10 182 C 90 160, 200 120, 360 70" stroke="var(--road2)" stroke-width="9" fill="none"/>
<path d="M70 236 L96 172 L196 140 L208 98 L262 82" stroke="#fff" stroke-width="11" fill="none" stroke-linejoin="round" stroke-linecap="round" opacity=".9"/>
<path d="M70 236 L96 172 L196 140 L208 98 L262 82" stroke="var(--action)" stroke-width="7" fill="none" stroke-linejoin="round" stroke-linecap="round"/>
<circle cx="70" cy="236" r="13" fill="#0A84FF" opacity=".25"/><circle cx="70" cy="236" r="8" fill="#0A84FF" stroke="#fff" stroke-width="3"/>
<g transform="translate(262 82)"><circle r="17" cy="-20" fill="var(--gold)" stroke="#fff" stroke-width="2.5"/>
<path d="M-6 -6 L0 2 L6 -6Z" fill="var(--gold)"/>
<path d="M0 -31a7 7 0 0 1 7 7c0 5-7 12-7 12s-7-7-7-12a7 7 0 0 1 7-7z" fill="#fff"/><circle cy="-24" r="2.6" fill="var(--gold)"/></g>
<text x="240" y="70" font-size="11" font-weight="700" fill="var(--text)" font-family="Noto Sans Arabic" text-anchor="start" direction="rtl">مأتم الزهراء (ع)</text>
<text x="343" y="292" font-size="10" fill="var(--muted)" font-family="-apple-system,sans-serif" text-anchor="end" direction="ltr">Maps · Legal</text>
</svg>"""

def sheet_body():
    behind = home_body()
    return f"""{behind}<div class="dim"></div><div class="sheet"><div class="grab"></div>
<div style="display:flex;gap:12px;align-items:flex-start"><div style="flex:1"><div class="sh1">مأتم الزهراء (ع) للرجال</div>
<div class="chips"><div class="chip">{I['pin']}المعامير</div><div class="chip">{I['man'].replace('22','16')}رجال</div></div></div>
<div class="close">{I['x']}</div></div>
<div class="map">{mapsvg()}</div>
<div class="rl">{I['car']}<span>12 دقيقة بالسيارة · 9.4 كم</span></div>
<div class="cta">{I['loc']}<span>ابدأ القيادة</span></div>
<div class="cap">يفتح الاتجاهات في خرائط Google</div>
<div class="sec">{I['share']}<span>مشاركة الموقع</span></div>
<div class="rep">{I['warn']}<span>الموقع غير صحيح؟ أبلغنا</span></div></div>"""

SHOTS = [
 ("dark", "كل مآتم البحرين<br><em>في مكان واحد</em>", f"أكثر من 500 مأتم في {len(areas)} منطقة", home_body()),
 ("dark", "ابحث بالاسم<br><em>ولو بدون همزة</em>", "بحث عربي ذكي يفهم طريقة كتابتك", search_body()),
 ("dark", "تصفّح حسب<br><em>المنطقة</em>", "وصفِّ المآتم: رجال أو نساء", area_body()),
 ("dark", "شاهد الطريق<br><em>ومدة الوصول</em>", "ثم ابدأ القيادة بضغطة واحدة", sheet_body()),
 ("light", "فاتح أو داكن<br><em>كما تحب</em>", "ويعمل حتى بدون إنترنت", home_body()),
]
for i, (t, h, s, b) in enumerate(SHOTS, 1):
    open(f"{out}/shot-{i}.html", "w").write(page(t, h, s, b))

NAME = sys.argv[3] if len(sys.argv) > 3 else "لوكيشن المآتم"
SUB = sys.argv[4] if len(sys.argv) > 4 else "دليل مآتم البحرين وطريقك إليها"
# App Store search-result preview (how the listing appears when someone searches)
prev = f"""<!DOCTYPE html><html lang="ar" dir="rtl"><head><meta charset="utf-8"><style>
*{{box-sizing:border-box;margin:0;padding:0}}
body{{width:393px;height:852px;overflow:hidden;background:#000;color:#fff;font-family:"Noto Sans Arabic",sans-serif;position:relative}}
.sb{{height:54px;display:flex;justify-content:space-between;align-items:center;padding:6px 30px 0;font-weight:700;font-size:17px;direction:ltr;font-family:-apple-system,"Noto Sans",sans-serif}}
.top{{padding:6px 16px 10px;display:flex;gap:10px;align-items:center}}
.sf{{flex:1;height:36px;border-radius:10px;background:#1C1C1E;display:flex;align-items:center;gap:7px;padding:0 9px;font-size:17px}}
.sf svg{{color:#8E8E93}}
.cancel{{color:#0A84FF;font-size:17px}}
.res{{padding:10px 20px}}
.app{{display:flex;gap:12px;align-items:center}}
.app img{{width:64px;height:64px;border-radius:14.5px;border:.5px solid #333;flex:none}}
.meta{{flex:1;min-width:0}}
.meta b{{display:block;font-size:17px;font-weight:600;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}}
.meta span{{display:block;font-size:13px;color:#8E8E93;line-height:1.5;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}}
.get{{background:#1C1C1E;color:#0A84FF;font-weight:800;font-size:15px;border-radius:15px;height:30px;width:74px;display:flex;align-items:center;justify-content:center;flex:none}}
.row{{display:flex;gap:8px;margin-top:14px}}
.row img{{flex:1;width:0;border-radius:10px;border:.5px solid #333}}
.tabs{{position:absolute;bottom:0;left:0;right:0;height:84px;background:rgba(22,22,24,.95);border-top:.5px solid #333;display:flex;justify-content:space-around;padding-top:8px;font-size:10px;color:#8E8E93}}
.tabs .on{{color:#0A84FF}}
</style></head><body>
<div class="sb"><span>9:41</span>{I['status']}</div>
<div class="top"><div class="sf">{I['search']}<span>مآتم البحرين</span></div><span class="cancel">إلغاء</span></div>
<div class="res"><div class="app"><img src="data:image/png;base64,{icon}"><div class="meta"><b>{NAME}</b><span>{SUB}</span></div><div class="get">تحميل</div></div>
<div class="row"><img src="shot-1.png"><img src="shot-2.png"><img src="shot-3.png"></div></div>
<div class="tabs"><span>اليوم</span><span>الألعاب</span><span>التطبيقات</span><span>Arcade</span><span class="on">البحث</span></div>
</body></html>"""
open(f"{out}/preview.html", "w").write(prev)
print("ok", len(areas))

# ---- iPad 13" (2064 x 2752 = 1032 x 1376 css @2x) ----
IPAD = """
html,body{width:1032px;height:1376px}
.hd{top:70px;left:60px;right:60px}
.hd h1{font-size:64px}
.hd p{font-size:24px;margin-top:12px}
.phone{top:400px;width:900px;height:1200px;margin-left:-450px;border-radius:44px;padding:16px}
.scr{width:868px;height:1168px;border-radius:30px}
.ui{width:640px;height:862px;transform:scale(1.35625)}
.island{display:none}
.sb{padding:6px 28px 0;height:36px;font-size:15px}
.grid{grid-template-columns:repeat(4,1fr)}
.sheet{top:60px;left:40px;right:40px;bottom:40px;border-radius:16px}
.home{width:300px;margin-left:-150px}
"""
def ipad_page(theme, h1, sub, body):
    return page(theme, h1, sub, body).replace("</style>", IPAD + "</style>")
def ipad_home(): 
    cells = "".join(f'<div class="area"><b>{a}</b><span>{n} مأتم</span></div>' for a, n in areas[:16])
    return home_body().replace(home_body().split('<div class="grid">')[1].split('</div></div>')[0] if False else "", "").replace(
        "".join(f'<div class="area"><b>{a}</b><span>{n} مأتم</span></div>' for a, n in areas[:12]), cells)
def ipad_list(body_fn, extra):
    return body_fn()
SH = [
 ("dark", "كل مآتم البحرين<br><em>في مكان واحد</em>", f"أكثر من 500 مأتم في {len(areas)} منطقة", ipad_home()),
 ("dark", "ابحث بالاسم<br><em>ولو بدون همزة</em>", "بحث عربي ذكي يفهم طريقة كتابتك", search_body().replace('[:7]', '')),
 ("dark", "تصفّح حسب<br><em>المنطقة</em>", "وصفِّ المآتم: رجال أو نساء", area_body()),
 ("dark", "شاهد الطريق<br><em>ومدة الوصول</em>", "ثم ابدأ القيادة بضغطة واحدة", sheet_body().replace(home_body(), ipad_home())),
 ("light", "فاتح أو داكن<br><em>كما تحب</em>", "ويعمل حتى بدون إنترنت", ipad_home()),
]
for i, (t, h, s, b) in enumerate(SH, 1):
    open(f"{out}/ipad-{i}.html", "w").write(ipad_page(t, h, s, b))
