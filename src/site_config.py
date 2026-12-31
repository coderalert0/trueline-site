"""Everything about Trueline that the site builder writes into pages: names, addresses, prices and the facts list.
Facts come from the app itself (code, StoreKit configuration, Info.plist): change them here when the app changes."""
from datetime import date

BASE = "https://coderalert0.github.io/trueline-site/"
PREFIX = "/trueline-site/"
APP_ID = "6844987205"   # the App Store Connect Apple ID (digits)
APP = f"https://apps.apple.com/us/app/id{APP_ID}" if APP_ID else ""   # the plain address, for structured data
# Every link a visitor can tap carries one campaign tag, so App Store Connect (Analytics › Campaigns) counts the downloads
# this site brings. One tag for the whole site: Apple shows a campaign only from five people on.
STORE = f"https://apps.apple.com/us/app/apple-store/id{APP_ID}?pt=128557981&ct=site-trueline&mt=8" if APP_ID else ""
NAME = "Trueline"
APP_NAME = "Tattoo Stencil Maker: Trueline"
ACCENT = (109, 46, 149)   # #6D2E95, the app's accent purple
THEME = ("#f7f5f9", "#100b14")   # browser bar colors, light and dark (style.css --bg)
CARD_BG = (247, 245, 249)
TERMS = "https://www.apple.com/legal/internet-services/itunes/dev/stdeula/"
UPDATED = "2026-12-18"
UPDATED_LONG = date.fromisoformat(UPDATED).strftime("%B %-d, %Y")
DEVICES = "For iPad and iPhone, iOS 17 or later"
TAGLINE = "The tattoo stencil maker for iPad and iPhone."
TAGLINE_LOWER = "the tattoo stencil maker for iPad and iPhone."
DISCLAIMER = "Trueline isn't affiliated with Apple, Procreate, Phomemo, Brother or any printer maker."
HOME_TITLE = "Trueline: Tattoo Stencil Maker for iPad and iPhone"
HOME_DESCRIPTION = ("Turn a photo, drawing or flash into a clean tattoo stencil on your iPad, traced not redrawn, and print it at "
                    "its real size. Unlimited stencils free, no account, no credits.")
SUMMARY = ("Trueline turns a photo, a drawing or flash into a clean tattoo stencil on the iPad or iPhone, traced from the "
           "picture rather than redrawn, in four styles: line art, outline, shading zones and hatching. Artists touch it up "
           "with a finger or Apple Pencil, set its real size in inches or centimeters, and print it at that size on an "
           "inkjet, a laser for a thermal copier or a thermal stencil printer (the Phomemo M08F straight over Bluetooth), with big pieces split across sheets. It also "
           "does typed lettering and a try-on-skin mock-up. There's no account, no credits, and pictures stay on the device.")
STATUS = (f"On the App Store: {STORE}" if APP else
          "Coming soon to the App Store (not yet available). This site describes the app and its planned prices.")
NAV = [("Features", "how"), ("Printing", "printing"), ("Pricing", "pricing")]
OG_ALT = "Trueline, the tattoo stencil maker for iPad and iPhone: your design, traced and printed at its real size"
CARD_LINES = ("Your design, traced,", "at its real size.")
CARD_SUB = ("Tattoo stencil maker for iPad and iPhone.", "Unlimited stencils free. No credits.")
CTA = ("Stencils from your own art", "Traced, not redrawn, touched up with Apple Pencil and printed at its real size. Unlimited stencils free, no account.")
GUIDE_ORDER = ["how-to-make-a-tattoo-stencil-from-a-photo", "turn-an-ai-tattoo-design-into-a-stencil", "turn-a-drawing-into-a-tattoo-stencil",
               "handwriting-tattoo-stencil", "outline-stencil-from-solid-black-design", "print-a-tattoo-stencil-without-a-thermal-printer",
               "print-a-tattoo-stencil-at-the-right-size", "free-tattoo-stencil-maker-iphone", "phomemo-m08f-tattoo-stencils",
               "thermal-stencil-printer-iphone"]
# Free tools: src/pages/<slug>.body.html, a page each, in the sitemap and llms.txt, linked from the home page and the footer.
# They run in the browser only (stencil-demo.js): nothing is uploaded.
TOOLS = {
    "stencil-from-photo": ("Free Photo to Stencil Converter, No Upload · Trueline",
                           "Turn a photo or drawing into tattoo stencil lines in your browser, free and with nothing uploaded. Then print it at real size with Trueline.",
                           "Photo to stencil", "Free photo to stencil converter"),
}
GUIDE_NOTE = "Guides summarize public sources."
PICTURE_NOTE = "The example pictures were made for these guides, some of them with AI. The stencils beside them are what Trueline traced."
CATEGORY = "DesignApplication"
FEATURE_LIST = ["Four stencil styles: line art, outline, shading zones, hatching", "Dotwork shading", "Background removal on the device",
                "Touch-up with finger or Apple Pencil", "Real size in inches or centimeters, with size rulers",
                "Real-size printing with AirPrint, Bluetooth (Phomemo M08F) and thermal printers' apps", "Big pieces split across sheets with overlap and crosshairs", "Several stencils on one sheet",
                "Print size check and test strip", "PNG, JPEG, PDF and SVG export", "Lettering with your own fonts",
                "Try on skin, curved around the limb", "Color and gray guide", "Unlimited prints and exports (Pro)"]
OFFERS = [("Trueline (free, unlimited stencils, 3 prints or exports a week)", "0"), ("Trueline Pro, monthly", "7.99"),
          ("Trueline Pro, yearly", "49.99")]
FACTS = [
    "New installs open on a photo traced into a stencil on the device in seconds, then make a stencil from the artist's own photo; Pro is only offered later, at a print or export. Any stencil can be shared as a before & after card (the photo and its stencil, with a small Made with Trueline mark); prints and real-size exports never carry a mark.",
    "Free photo to stencil converter on this site: it traces a picture in the browser (nothing uploaded) into a simple outline or line-art preview, up to 900 pixels, without real size; the app does the full-quality stencil.",
    "Free, with no account and no credits: unlimited stencils in every style, touch-ups, lettering, try on skin, the color guide, the size check and test strip, and 3 prints or exports a week.",
    "Trueline Pro costs $7.99 a month or $49.99 a year (new subscribers get a 1-week free trial on the yearly plan), in the US. It makes prints and exports unlimited, including big pieces tiled across sheets.",
    "Stencil styles: Line art keeps the lines of a drawing, flash or lettering exactly as drawn; Outline traces a photo; Shading zones adds the borders of light, mid and dark areas; Hatching adds hatching, or dots for dotwork, in the shadows. Detail, darkness, clean-up, smoothing and line weight are adjustable, and the line weight is shown in millimeters at the set size.",
    "Size: the stencil's width is typed in inches or centimeters; rulers along the stencil show its real size as you zoom. Printing keeps that size: AirPrint prints directly (including Brother PocketJet PJ-773 and PJ-883 on Wi-Fi), the Phomemo M08F prints straight from Trueline over Bluetooth with a printer darkness setting, other thermal stencil printers (Phomemo M832 and TA81, MHT-P8008, VEVOR and others) get an image exactly as wide as their paper through their own app, and files carry their real size.",
    "Big pieces are split across sheets with overlap and crosshairs, any one sheet can be printed again, and roll printers get one long strip. A one-time size check corrects printers that scale, and a test strip shows which line weights a printer and paper hold. Several stencils can share one sheet, each at its own size, and the size ruler can be turned off to save paper.",
    "Bring pictures in from Photos, the camera, Files, the clipboard, Procreate, Clip Studio or Mail (PNG, JPEG, HEIC, TIFF, PSD or PDF), or scan a drawing on paper and straighten it.",
    "Privacy: no account, no server, no analytics, no advertising and no third-party code. Pictures, stencils and fonts are processed and stored on the device and never sent anywhere; the only internet request asks Apple whether the install came from an Apple search ad.",
    "Runs on iPad and iPhone with iOS 17 or later, in English, Spanish, Brazilian Portuguese, French, German, Italian, Polish and Dutch. " + STATUS,
    "Support: email, answered by a person.",
]
DOCS = {
    "support": ("Trueline Support: Help and Troubleshooting", "Help with Trueline: stencil styles, getting the size right, printers, lettering, a new iPad, and Pro billing. A person answers by email."),
    "privacy": ("Privacy Policy · Trueline", "Trueline has no account, no server and no analytics: your pictures and stencils are processed and stored on your device."),
    "terms": ("Terms of Use · Trueline", "Trueline's terms: what's free, Trueline Pro subscriptions, trials, auto-renewal and cancelling, and your artwork."),
}
NOT_FOUND = ('<div class="doc"><h1>Page not found</h1><p>That page has moved or never existed.</p><p><a href="/trueline-site/">Go to '
             'Trueline\'s home page</a> or <a href="/trueline-site/support.html">get support</a>.</p></div>')
LLMS_APP = f"""- [Home page]({BASE}): What Trueline does, printing at real size, free and Pro, questions
- [Free photo to stencil converter]({BASE}stencil-from-photo.html): Traces a picture into stencil lines in the browser, nothing uploaded
- [Support]({BASE}support.html): Styles, size, printers, lettering, a new iPad, billing
- [Privacy Policy]({BASE}privacy.html): No account, no server, no analytics; pictures and stencils stay on the device
- [Terms of Use]({BASE}terms.html): What's free, Pro subscriptions and trials, your artwork; on top of Apple's standard license agreement ({TERMS})"""
