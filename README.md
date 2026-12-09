# لوكيشن المآتم | MatamMaps (public site and store assets)

Public pages and App Store material for the MatamMaps iPhone app. The app's source code is kept in a separate private repository.

| What | Where | Live URL (GitHub Pages) |
|---|---|---|
| Marketing page | `index.html` | https://ialmosawi.github.io/matammaps/ |
| Privacy policy | `privacy.html` | https://ialmosawi.github.io/matammaps/privacy.html |
| Support | `support.html` | https://ialmosawi.github.io/matammaps/support.html |
| App Store Connect text (Arabic + English) | `appstore/metadata.md` | |
| Screenshots, 6.9" (1320 × 2868) | `appstore/screenshots/iphone-6.9/` | |
| Search-result preview | `appstore/search-result-preview.png` | |

## Turn on GitHub Pages
Settings › Pages › Build and deployment › Source: **Deploy from a branch**, Branch: **main**, Folder: **/ (root)** › Save. The URLs above work a minute later.

## When the app is approved
In `index.html`, replace the "قريباً على App Store" button with the App Store link (see the comment there).

## Regenerating screenshots
`appstore/source/gen.py` builds the screenshot pages from the app's data file and icon; `render.js` renders them with Playwright at 3x. Both need the private app repo checked out:

    python3 gen.py <path-to-app-repo> out && node render.js "$PWD/out"

Fonts: Noto Kufi Arabic and Noto Sans Arabic (SIL OFL).

Contact: matmmaps@gmail.com
