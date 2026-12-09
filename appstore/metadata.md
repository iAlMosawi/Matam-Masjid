# App Store Connect: everything to fill in

Copy each value into App Store Connect. Character limits are checked.
Pages (privacy, support, marketing) are in this public repo and served by GitHub Pages; see "Links" below.

---

## 1. App Information (App Store Connect › your app › App Information)

| Field | Value |
|---|---|
| Name (30) | `لوكيشن المآتم` (13). Kept short so it shows in full in search results; a longer name is cut to "لوكيشن المآتم \| Mat…" on a normal iPhone |
| Subtitle (30) | `دليل مآتم البحرين وطريقك إليها` (30) |
| Bundle ID | `com.matammaps.app` |
| SKU | whatever you used when creating the record (e.g. `matammaps-001`) |
| Primary language | Arabic |
| Primary category | Navigation |
| Secondary category | Reference |
| Content rights | "Does your app contain, show, or access third-party content?" → **Yes**, and "Do you have the necessary rights?" → **Yes**. The list comes from matammaps.com's public sheet, so get the site owner's OK in writing first. |
| Age rating | Answer **None / No** to every question → **4+** |

### English (U.K. or U.S.) localization: add it so English searches find the app
| Field | Value |
|---|---|
| Name | `MatamMaps` (9). Short for the same reason |
| Subtitle | `Find and drive to any majlis` (28) |

---

## 2. Pricing and Availability
- Price: **Free** (Tier 0)
- Availability: **Bahrain** at least. All countries is fine too (Bahraini diaspora, GCC visitors).
- Distribution: **Public** is the default. For unlisted, submit normally and then file Apple's request form (see section 8).

---

## 3. App Privacy (App Store Connect › App Privacy)
- Privacy Policy URL: `https://ialmosawi.github.io/matammaps/privacy.html`
- "Do you or your third-party partners collect data from this app?" → **No, we do not collect data from this app.**
  - Why that's correct: location is used on the device only and never leaves it; there is no account, analytics, ads or server.
- Result shown on the store: **Data Not Collected**.

---

## 4. Version page (iOS App › 1.0 Prepare for Submission)

### Promotional text (170). Can change any time without review
**Arabic**
```
أكثر من 500 مأتم في 71 منطقة بالبحرين. ابحث بالاسم، تصفّح المناطق، وشاهد الطريق ومدة الوصول ثم ابدأ القيادة بضغطة.
```
**English**
```
500+ majalis across 71 areas of Bahrain. Search by name, browse by area, see the route and drive time, then start driving with one tap.
```

### Description (4000)
**Arabic**
```
لوكيشن المآتم هو دليلك السريع إلى مآتم وحسينيات البحرين.

ابحث عن أي مأتم بالاسم، أو تصفّح حسب المنطقة، واعرف موقعه على الخريطة والطريق إليه من مكانك، ثم ابدأ القيادة بضغطة واحدة.

• أكثر من 500 مأتم في 71 منطقة
• بحث ذكي بالعربية: يتجاهل الهمزات والتشكيل والتاء المربوطة
• تصفية المآتم حسب النوع: رجال أو نساء
• خريطة داخل التطبيق تعرض الطريق ومدة الوصول بالسيارة
• زر «ابدأ القيادة» يفتح الاتجاهات في خرائط Google
• مشاركة موقع المأتم مع العائلة والأصدقاء
• اقترح مأتماً غير موجود أو أبلغ عن موقع غير صحيح
• الوضع الفاتح والداكن
• يعمل بدون إنترنت بآخر نسخة محفوظة من القائمة، ويتحدّث تلقائياً عند الاتصال

الخصوصية أولاً: لا حساب، لا إعلانات، لا تتبّع. موقعك يُستخدم على جهازك فقط لرسم الطريق.

البيانات من موقع matammaps.com.
```
**English**
```
MatamMaps is the quickest way to find any ma'tam (majlis / hussainiya) in Bahrain and get there.

Search by name or browse by area, see the majlis on the map with the route and drive time from where you are, then start driving with one tap.

• 500+ majalis across 71 areas
• Smart Arabic search that ignores hamza, diacritics and ta marbuta
• Filter by men's or women's majalis
• In-app map with route and drive time
• "Start driving" opens turn-by-turn directions in Google Maps
• Share a majlis location with family and friends
• Suggest a missing majlis or report a wrong location
• Light and dark mode
• Works offline with the last saved list and updates itself when online

Privacy first: no account, no ads, no tracking. Your location stays on your device and is only used to draw the route.

Data from matammaps.com.
```

### Keywords (100, comma-separated, no spaces; words already in the name are left out)
**Arabic** (98; includes `matammaps` so the English brand name still finds the Arabic listing)
```
مأتم,حسينية,البحرين,عاشوراء,محرم,مجلس,مجالس,خريطة,موقع,منطقة,نساء,رجال,اتجاهات,عزاء,منبر,matammaps
```
**English** (99)
```
matam,maatam,majlis,majalis,hussainiya,bahrain,ashura,muharram,map,location,directions,azza,lecture
```

### Links
| Field | URL |
|---|---|
| Support URL | `https://ialmosawi.github.io/matammaps/support.html` |
| Marketing URL | `https://ialmosawi.github.io/matammaps/` |
| Privacy Policy URL | `https://ialmosawi.github.io/matammaps/privacy.html` |

These pages live in the public repo `iAlMosawi/matammaps` and go live once GitHub Pages is on (repo Settings › Pages › Source: Deploy from a branch, `main`, folder `/ (root)`).

### Version and copyright
| Field | Value |
|---|---|
| Version | `1.0` (Xcode › target › General › Version must match. Your local Xcode currently has 27.10; set it to 1.0 or use 27.10 here too) |
| Copyright | `2026 Sayed Ahmed AlMoosawi` |
| What's New | Not shown for 1.0 |

### Screenshots
Upload the five files in `appstore/screenshots/iphone-6.9/` (1320 × 2868) to the **6.9" display** slot. If App Store Connect shows the **6.1"/6.3"** slot instead, use `appstore/screenshots/iphone-6.3/` (1206 × 2622). App Store Connect scales them for smaller iPhones, so no other sizes are required. iPad 13" screenshots (2064 × 2752) are in `appstore/screenshots/ipad-13/`, if App Store Connect asks for them.

Order: 01 Home → 02 Search → 03 Area → 04 Route → 05 Light mode.

`appstore/search-result.png` shows how the listing will look in App Store search on a 6.1"/6.3" iPhone (393 pt wide, measured: name 102 pt and subtitle at 13 pt both fit the ~190 pt text area) (icon, name, subtitle, first three screenshots); `search-result-preview.png` is the same on a full phone screen. `appstore/header.png` is a wide banner for the website and social posts. The App Store doesn't show a header in search results; it shows the icon, name, subtitle and the first three screenshots, so the screenshot headlines are sized (45 pt on the canvas) to stay readable as small thumbnails.

### Creative assets (Apple's new product page header and search results art)
Specs from Apple's [Creative assets specifications](https://developer.apple.com/help/app-store-connect/reference/app-information/creative-assets-specifications). No alpha channel in either file.

| Placement | File | Size | Apple's spec | Safe area |
|---|---|---|---|---|
| Product page header | `appstore/creative/product-page-header.png` | 3840 × 1646 PNG | 21:9, 3840 × 1646, .png | icon, name and tagline sit inside 1646 × 661 at (1097, 493) |
| Search results | `appstore/creative/search-results.png` | 3840 × 2560 PNG | 3:2, 1920 × 1280 to 3840 × 2560 | text sits inside 2168 × 1030 at (836, 765) |

Outside the safe area there are only phones, which can be cropped on smaller screens. The `*-safe-area-check.png` files show the safe area as a dashed box.

### App Review Information
- Sign-in required: **No**
- Contact: your name, phone and email
- Notes (paste):
```
No account or sign-in is needed.
The app is a directory of majalis (ma'tams) in Bahrain. The list is downloaded from the public Google Sheet that powers matammaps.com, with a bundled copy for offline use. We have the site owner's permission to use this data.
Location permission is optional: it is used on-device only to draw the route and drive time in the in-app map (MapKit). Tap any majlis, then "اذهب" to see the map; "ابدأ القيادة" opens Google Maps directions.
"اقترح مأتم" and "الموقع غير صحيح؟" open the user's mail app with a prefilled email; nothing is sent automatically.
We plan to request unlisted distribution for this app.
```

---

## 5. Export compliance
`ITSAppUsesNonExemptEncryption = NO` is already in the build, so App Store Connect won't ask.

## 6. Build
Upload from Xcode (Product › Archive › Distribute App › App Store Connect › Upload), then select the build on the version page.

## 7. Submit
"Add for Review" → "Submit to App Review".

## 8. Unlisted (optional)
After submitting, fill in Apple's form: https://developer.apple.com/contact/request/unlisted-app/
Apple decides; if they refuse, the app is simply public.
