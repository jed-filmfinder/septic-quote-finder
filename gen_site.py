"""
Generates the lead-gen site: a homepage plus one SEO landing page per
rural town, for the septic tank / cesspit emptying niche.

This site is a REFERRAL/QUOTE-COMPARISON service, not a claimed septic
operator — it doesn't own trucks or hold a waste carrier licence, so it
never claims to. Copy is written accordingly: "connects you with
licensed local contractors," not "we are licensed." Don't change that
positioning without checking it stays accurate to what the business
actually is at the time.

No phone number is shown yet because there isn't a real one connected —
a fake/unmonitored number publicly listed would fail real callers.
Add one (PLACEHOLDER_PHONE_*) once a real tracked number exists, then
regenerate.

Also generates robots.txt, sitemap.xml and llms.txt so both
conventional search engines and AI answer engines (ChatGPT, Claude,
Perplexity etc., which read robots.txt and increasingly llms.txt) can
crawl and cite the site properly.
"""

import os
import shutil
import uuid
from datetime import date

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))

BUSINESS_NAME = "Septic Quote Finder"
SITE_DOMAIN_PLACEHOLDER = "https://septicquotefinder.co.uk"
CUSTOM_DOMAIN = "septicquotefinder.co.uk"  # written to docs/CNAME for GitHub Pages

# Google Analytics 4 property created 2026-12-25 under the site owner's
# existing Google account (not a new account) so traffic is actually visible.
GA4_MEASUREMENT_ID = "G-ZK1JL1C2T9"

# Set to a real number once you have one (e.g. a VoIP/call-tracking number),
# then flip SHOW_PHONE to True and regenerate.
SHOW_PHONE = False
PLACEHOLDER_PHONE_DISPLAY = "0800 XXX XXXX"
PLACEHOLDER_PHONE_TEL = "tel:+448000000000"

# FormSubmit.co needs no account signup — the first submission sends a
# one-time confirmation link to this inbox, after which it forwards every
# submission there automatically. Change this if the destination inbox changes.
LEAD_EMAIL = "septicquotefinder@gmail.com"
FORM_ACTION = f"https://formsubmit.co/{LEAD_EMAIL}"

OUT_DIR = "docs"  # GitHub Pages serves straight from a /docs folder on main

# Rural East of England towns with a high share of homes off mains
# sewage (septic tanks / cesspits common) and thin dedicated competition
# per our research — not an exhaustive list, a starting set to launch
# and expand from based on which pages actually get traffic.
TOWNS = [
    {"name": "King's Lynn", "county": "Norfolk", "slug": "kings-lynn"},
    {"name": "Downham Market", "county": "Norfolk", "slug": "downham-market"},
    {"name": "Swaffham", "county": "Norfolk", "slug": "swaffham"},
    {"name": "Fakenham", "county": "Norfolk", "slug": "fakenham"},
    {"name": "Diss", "county": "Norfolk", "slug": "diss"},
    {"name": "Thetford", "county": "Norfolk", "slug": "thetford"},
    {"name": "Wymondham", "county": "Norfolk", "slug": "wymondham"},
    {"name": "Bungay", "county": "Suffolk", "slug": "bungay"},
    {"name": "Halesworth", "county": "Suffolk", "slug": "halesworth"},
    {"name": "Beccles", "county": "Suffolk", "slug": "beccles"},
    {"name": "Spalding", "county": "Lincolnshire", "slug": "spalding"},
    {"name": "Holbeach", "county": "Lincolnshire", "slug": "holbeach"},
    {"name": "Sleaford", "county": "Lincolnshire", "slug": "sleaford"},
]

# ---------- hero illustration: a plain line-art cross-section of a ----------
# septic tank, buried between a house and a soakaway, with an access hatch.
# This is the one deliberate visual flourish — it's specific to the subject
# and impossible to mistake for stock/template art.
HERO_SVG = """<svg class="hero-diagram" viewBox="0 0 360 260" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Diagram of a septic tank buried between a house and a soakaway drainage field">
  <line x1="10" y1="150" x2="350" y2="150" stroke="#16231F" stroke-width="2"/>
  <g stroke="#2B4A43" stroke-width="2">
    <line x1="20" y1="150" x2="16" y2="142"/><line x1="32" y1="150" x2="28" y2="142"/>
    <line x1="300" y1="150" x2="296" y2="142"/><line x1="312" y1="150" x2="308" y2="142"/>
    <line x1="324" y1="150" x2="320" y2="142"/><line x1="336" y1="150" x2="332" y2="142"/>
  </g>
  <path d="M40 150 L40 100 L75 70 L110 100 L110 150 Z" fill="none" stroke="#16231F" stroke-width="2.5"/>
  <rect x="55" y="115" width="18" height="35" fill="none" stroke="#16231F" stroke-width="2"/>
  <path d="M110 110 L150 110 L150 160" fill="none" stroke="#2B4A43" stroke-width="2.5"/>
  <rect x="150" y="160" width="95" height="55" rx="3" fill="none" stroke="#16231F" stroke-width="2.5"/>
  <line x1="197" y1="160" x2="197" y2="215" stroke="#16231F" stroke-width="1.5"/>
  <rect x="180" y="150" width="34" height="12" fill="#F2EFE4" stroke="#16231F" stroke-width="2"/>
  <path d="M197 136 L197 154" stroke="#B9842A" stroke-width="3" marker-end="url(#arrow)"/>
  <defs>
    <marker id="arrow" markerWidth="8" markerHeight="8" refX="4" refY="4" orient="auto">
      <path d="M0,0 L8,4 L0,8 Z" fill="#B9842A"/>
    </marker>
  </defs>
  <path d="M245 185 L280 185" fill="none" stroke="#2B4A43" stroke-width="2.5"/>
  <circle cx="300" cy="185" r="4" fill="none" stroke="#93432C" stroke-width="1.8"/>
  <circle cx="312" cy="178" r="3" fill="none" stroke="#93432C" stroke-width="1.8"/>
  <circle cx="312" cy="193" r="3" fill="none" stroke="#93432C" stroke-width="1.8"/>
  <circle cx="324" cy="185" r="3.5" fill="none" stroke="#93432C" stroke-width="1.8"/>
</svg>"""

ICON_SHIELD = '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="#2B4A43" stroke-width="2"><path d="M12 3l7 3v5c0 4.5-3 8-7 10-4-2-7-5.5-7-10V6l7-3z"/><path d="M9 12l2 2 4-4"/></svg>'
ICON_CLOCK = '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="#2B4A43" stroke-width="2"><circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 3"/></svg>'
ICON_TAG = '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="#2B4A43" stroke-width="2"><path d="M3 11V5a2 2 0 012-2h6l10 10-8 8L3 11z"/><circle cx="7.5" cy="7.5" r="1.3" fill="#2B4A43" stroke="none"/></svg>'
ICON_CHECK = '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="#2B4A43" stroke-width="2"><circle cx="12" cy="12" r="9"/><path d="M8 12l3 3 5-6"/></svg>'

HEAD = """<!DOCTYPE html>
<html lang="en-GB">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{title}</title>
<meta name="description" content="{description}">
<link rel="canonical" href="{canonical}">
<meta name="robots" content="index, follow">
<meta property="og:type" content="website">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{description}">
<meta property="og:url" content="{canonical}">
<meta name="twitter:card" content="summary">
<link rel="stylesheet" href="{css_path}styles.css">
<script async src="https://www.googletagmanager.com/gtag/js?id=GA4_ID"></script>
<script>
  window.dataLayer = window.dataLayer || [];
  function gtag(){{dataLayer.push(arguments);}}
  gtag('js', new Date());
  gtag('config', 'GA4_ID');
</script>
{schema}
</head>
<body>
""".replace("GA4_ID", GA4_MEASUREMENT_ID)

TOP_BAR = """
<div class="callbar" style="background:var(--ink);color:var(--paper-light);font-size:14px;padding:7px 0;">
  <div class="container" style="display:flex;justify-content:space-between;">
    <span>Free, no-obligation quotes &middot; East Anglia</span>
    <a href="#quote" style="color:inherit;font-weight:600;text-decoration:none;">Get a quote &rarr;</a>
  </div>
</div>
"""


def header(root_prefix: str) -> str:
    phone_html = (
        f'<a class="btn btn-ghost" href="{PLACEHOLDER_PHONE_TEL}">{PLACEHOLDER_PHONE_DISPLAY}</a>'
        if SHOW_PHONE else
        '<a class="btn btn-ghost" href="#quote">Get a quote</a>'
    )
    return f"""
<header class="site">
  <div class="container">
    <a class="logo" href="{root_prefix}index.html">Septic Quote <em>Finder</em></a>
    {phone_html}
  </div>
</header>
"""


def lead_form(context_label: str) -> str:
    # HTML ids can't safely contain spaces/apostrophes (e.g. "King's Lynn"),
    # so build a separate slug for element ids and keep context_label only
    # for the human-readable hidden field values.
    id_slug = "".join(c.lower() if c.isalnum() else "-" for c in context_label).strip("-")
    return f"""
<div class="lead-form">
  <h3>Get a quote</h3>
  <p class="sub">Takes about a minute. No cost, no obligation.</p>
  <form action="{FORM_ACTION}" method="POST">
    <input type="hidden" name="_subject" value="New quote request: {context_label}">
    <input type="hidden" name="_template" value="table">
    <input type="hidden" name="_captcha" value="false">
    <input type="text" name="_honey" style="display:none" tabindex="-1" autocomplete="off">
    <label for="name-{id_slug}">Name</label>
    <input id="name-{id_slug}" name="name" type="text" required>

    <label for="phone-{id_slug}">Phone number</label>
    <input id="phone-{id_slug}" name="phone" type="tel" required>

    <label for="postcode-{id_slug}">Postcode</label>
    <input id="postcode-{id_slug}" name="postcode" type="text" required>

    <label for="details-{id_slug}">Anything we should know? (optional)</label>
    <textarea id="details-{id_slug}" name="details" placeholder="e.g. 2-bed house, tank hasn't been emptied in 3 years"></textarea>

    <label class="consent-label" for="consent-{id_slug}">
      <input id="consent-{id_slug}" name="consent" type="checkbox" required>
      I agree to my details being passed to a contractor so they can contact me about this quote. See our <a href="{"../" if context_label != "homepage" else ""}privacy.html" target="_blank" rel="noopener">privacy policy</a>.
    </label>

    <input type="hidden" name="source_page" value="{context_label}">
    <button type="submit">Send quote request</button>
  </form>
  <p class="note">We pass your details to a licensed local contractor, who usually calls you back within a working day.</p>
</div>
"""


def footer(root_prefix: str = "") -> str:
    phone_line = f"<p>Call {PLACEHOLDER_PHONE_DISPLAY}</p>" if SHOW_PHONE else ""
    guide_links = " &middot; ".join(
        f'<a href="{root_prefix}guides/{g["slug"]}.html">{g["title"]}</a>' for g in GUIDES
    )
    return f"""
<footer>
  <div class="container">
    <p><strong>{BUSINESS_NAME}</strong> helps homeowners and businesses off mains drainage across Norfolk, Suffolk and Lincolnshire find a licensed septic tank or cesspit emptying contractor. We don't carry out the work ourselves. Every enquiry goes to a vetted local contractor.</p>
    {phone_line}
    <p>Contact: <a href="mailto:{LEAD_EMAIL}">{LEAD_EMAIL}</a></p>
    <p>Guides: {guide_links}</p>
    <p><a href="{root_prefix}privacy.html">Privacy policy</a></p>
  </div>
</footer>
</body>
</html>
"""


def faq_list(town_name: str):
    return [
        ("How often does a septic tank actually need emptying?",
         f"Most households around {town_name} empty theirs every one to three years. It depends on "
         "how many people live there and how big the tank is. A tank serving a holiday let or a "
         "large family fills faster than one serving a couple. If you're not sure when yours was "
         "last done, mention that when you request a quote and the contractor can advise."),
        ("What does it cost?",
         "It varies with tank size and how easy the tank is to access, but contractors in our network "
         "quote a fixed price up front. You'll know the cost before anyone turns up, with no surprise "
         "call-out charges added afterwards."),
        ("How fast can someone actually come out?",
         f"For a routine job covering {town_name} and nearby villages, most contractors can fit you in "
         "within the week. If your tank is overflowing or backing up, say so when you get in touch, "
         "as that usually gets prioritised."),
        ("Are the contractors properly licensed?",
         "We only pass enquiries to contractors who hold a current waste carrier licence and public "
         "liability insurance. It's reasonable to ask to see the licence number when they call. A "
         "legitimate contractor will have no issue showing it."),
    ]


def faq_html(town_name: str) -> str:
    return "".join(
        f'<div class="faq-item"><h3>{q}</h3><p>{a}</p></div>' for q, a in faq_list(town_name)
    )


def faq_schema(town_name: str) -> str:
    items = ",\n".join(
        f'''    {{
      "@type": "Question",
      "name": "{q}",
      "acceptedAnswer": {{"@type": "Answer", "text": "{a}"}}
    }}''' for q, a in faq_list(town_name)
    )
    return f"""<script type="application/ld+json">
{{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
{items}
  ]
}}
</script>"""


def service_schema(town) -> str:
    return f"""<script type="application/ld+json">
{{
  "@context": "https://schema.org",
  "@type": "Service",
  "name": "{BUSINESS_NAME}",
  "areaServed": "{town['name']}, {town['county']}",
  "serviceType": "Septic tank and cesspit emptying referral service",
  "description": "Connects homeowners in {town['name']}, {town['county']} with licensed local septic tank and cesspit emptying contractors.",
  "email": "{LEAD_EMAIL}"
}}
</script>"""


PROCESS_STEPS = [
    ("Tell us what's going on", "A minute on the form: your postcode and roughly what you need."),
    ("We find who covers your area", "We match you with a licensed contractor already working near you."),
    ("They call you with a price", "A fixed quote before any work starts, with no obligation to book."),
]


def process_steps_html() -> str:
    steps_html = "".join(
        f'<div class="step"><div class="step-label">{label}</div><p>{desc}</p></div>'
        for label, desc in PROCESS_STEPS
    )
    return f'<div class="steps">{steps_html}</div>'


REASONS = [
    (ICON_SHIELD, "Licensed contractors only",
     "Every contractor we pass work to holds a current waste carrier licence and insurance. Checkable, not just claimed."),
    (ICON_CLOCK, "Usually a callback within a day",
     "Most enquiries get a response the same or next working day, not a week of silence."),
    (ICON_TAG, "Fixed price, told upfront",
     "You hear the price before anyone drives out, with no surprise add-ons once they're on site."),
    (ICON_CHECK, "No cost, no obligation",
     "Getting a quote is free, and there's no pressure to book if the price or timing isn't right."),
]


def reasons_html() -> str:
    items = "".join(
        f'<div class="reason">{icon}<div><h3>{title}</h3><p>{desc}</p></div></div>'
        for icon, title, desc in REASONS
    )
    return f'<div class="reasons">{items}</div>'


def organization_schema() -> str:
    return f"""<script type="application/ld+json">
{{
  "@context": "https://schema.org",
  "@type": "Organization",
  "name": "{BUSINESS_NAME}",
  "url": "{SITE_DOMAIN_PLACEHOLDER}/",
  "email": "{LEAD_EMAIL}",
  "areaServed": ["Norfolk", "Suffolk", "Lincolnshire"],
  "description": "Free referral service matching homeowners and businesses off mains drainage with licensed, insured septic tank and cesspit emptying contractors across Norfolk, Suffolk and Lincolnshire."
}}
</script>
<script type="application/ld+json">
{{
  "@context": "https://schema.org",
  "@type": "WebSite",
  "name": "{BUSINESS_NAME}",
  "url": "{SITE_DOMAIN_PLACEHOLDER}/"
}}
</script>"""


def breadcrumb_schema(items: list) -> str:
    # items: list of (name, url) tuples, in order from home to current page
    list_items = ",\n".join(
        f'''    {{
      "@type": "ListItem",
      "position": {i + 1},
      "name": "{name}",
      "item": "{url}"
    }}''' for i, (name, url) in enumerate(items)
    )
    return f"""<script type="application/ld+json">
{{
  "@context": "https://schema.org",
  "@type": "BreadcrumbList",
  "itemListElement": [
{list_items}
  ]
}}
</script>"""


def build_index():
    town_links = "".join(
        f'<a href="towns/{t["slug"]}.html">{t["name"]}, {t["county"]}</a>' for t in TOWNS
    )
    body = f"""
{TOP_BAR}
{header("")}
<section class="hero">
  <div class="container">
    <div>
      <h1>Find a septic tank contractor who'll actually turn up</h1>
      <p class="lead">If your place isn't on mains drainage, we'll put you in touch with a licensed, insured contractor covering your part of Norfolk, Suffolk or Lincolnshire. Free, no obligation.</p>
      <a class="btn btn-primary" href="#quote">Get a free quote</a>
    </div>
    {HERO_SVG}
  </div>
</section>

<section class="band">
  <div class="container">
    <h2>How it works</h2>
    <p class="section-intro">Three steps, nothing to sign, nothing to pay until you've agreed a price.</p>
    {process_steps_html()}
  </div>
</section>

<section>
  <div class="container">
    <h2>Areas we cover</h2>
    <p class="section-intro">A dedicated page for each town, or just request a quote below and we'll sort out who covers you.</p>
    <div class="town-list">{town_links}</div>
  </div>
</section>

<section class="band">
  <div class="container">
    <h2>Why people use us instead of searching themselves</h2>
    <p class="section-intro">Ringing round half a dozen numbers and getting no answer is the usual alternative. This is the quicker way.</p>
    {reasons_html()}
  </div>
</section>

<section id="guides">
  <div class="container">
    <h2>Guides</h2>
    <p class="section-intro">Worth a read if you're not sure whether, or how urgently, you need emptying.</p>
    <div class="town-list">{"".join(f'<a href="guides/{g["slug"]}.html">{g["title"]}</a>' for g in GUIDES)}</div>
  </div>
</section>

<section id="quote">
  <div class="container split">
    <div>
      <h2>Not sure if you even need emptying yet?</h2>
      <p>Slow drains, a bad smell near the tank, or it's simply been a couple of years since anyone looked at it. Any of those is worth getting checked. Tell us roughly what's going on and we'll pass it to a contractor who covers your area.</p>
    </div>
    {lead_form("homepage")}
  </div>
</section>
{footer()}
"""
    html = HEAD.format(
        title=f"{BUSINESS_NAME}: Septic Tank Emptying Quotes, Norfolk, Suffolk &amp; Lincolnshire",
        description="Get matched with a licensed septic tank and cesspit emptying contractor across Norfolk, Suffolk and Lincolnshire. Free quotes, no obligation.",
        canonical=f"{SITE_DOMAIN_PLACEHOLDER}/",
        css_path="",
        schema=organization_schema(),
    ) + body
    with open(os.path.join(OUT_DIR, "index.html"), "w") as f:
        f.write(html)


def build_town_page(town):
    other_towns = [t for t in TOWNS if t["slug"] != town["slug"]][:6]
    other_links = "".join(f'<a href="{t["slug"]}.html">{t["name"]}</a>' for t in other_towns)

    body = f"""
{TOP_BAR}
{header("../")}
<nav class="breadcrumb container" aria-label="Breadcrumb"><a href="../index.html">Home</a> / {town['name']}</nav>
<section class="hero">
  <div class="container">
    <div>
      <h1>Septic tank emptying in {town['name']}, {town['county']}</h1>
      <p class="lead">Free, no-obligation quotes from a licensed, insured contractor already covering {town['name']} and the villages around it.</p>
      <a class="btn btn-primary" href="#quote">Get a free quote</a>
    </div>
    {HERO_SVG}
  </div>
</section>

<section class="band" id="quote">
  <div class="container split">
    <div>
      <h2>If you're off mains drainage near {town['name']}</h2>
      <p>Plenty of properties around {town['name']} and the wider {town['county']} countryside rely on a
      septic tank or cesspit rather than mains sewage. When it's due, we connect you with a contractor
      already working in the area, rather than you ringing round cold.</p>
      <h2>Questions people usually ask</h2>
      {faq_html(town['name'])}
    </div>
    {lead_form(town['name'])}
  </div>
</section>

<section>
  <div class="container">
    <h2>Nearby areas</h2>
    <div class="town-list">{other_links}<a href="../index.html">See all areas</a></div>
  </div>
</section>
{footer("../")}
"""
    html = HEAD.format(
        title=f"Septic Tank Emptying Quotes in {town['name']} | {BUSINESS_NAME}",
        description=f"Free septic tank and cesspit emptying quotes in {town['name']}, {town['county']} "
                     f"from licensed, insured local contractors.",
        canonical=f"{SITE_DOMAIN_PLACEHOLDER}/towns/{town['slug']}.html",
        css_path="../",
        schema=service_schema(town) + "\n" + faq_schema(town["name"]) + "\n" + breadcrumb_schema([
            ("Home", f"{SITE_DOMAIN_PLACEHOLDER}/"),
            (f"{town['name']}, {town['county']}", f"{SITE_DOMAIN_PLACEHOLDER}/towns/{town['slug']}.html"),
        ]),
    ) + body
    with open(os.path.join(OUT_DIR, "towns", f"{town['slug']}.html"), "w") as f:
        f.write(html)


GUIDES = [
    {
        "slug": "how-much-does-septic-tank-emptying-cost",
        "title": "How much does septic tank emptying cost in the UK?",
        "description": "What septic tank and cesspit emptying actually costs in the UK, what makes "
                        "the price go up or down, and how to avoid paying more than you need to.",
        "sections": [
            ("What you're actually paying for", [
                "The price mainly comes down to two things: how much needs pumping out, and how "
                "easy the tank is to get a tanker close to. A straightforward tank with good "
                "vehicle access costs less to empty than one tucked behind a building or down a "
                "narrow track, because the contractor needs more hose, more time, or a smaller "
                "specialist vehicle.",
                "Tank size matters too. A cesspit holding everything with no outlet generally costs "
                "more per visit than a septic tank of the same size, simply because a cesspit's "
                "contents are more concentrated and the visit itself usually needs emptying in full "
                "rather than a partial pump-out.",
            ]),
            ("Why quotes vary between contractors", [
                "Distance from the contractor's base affects price, which is one reason a contractor "
                "already working near you tends to quote more competitively than one driving a long "
                "way out. Time of year plays a part as well. Many contractors are busier in the "
                "run-up to Christmas and over summer when more people check on things before guests "
                "arrive, so booking ahead of a known busy period usually gets a better rate than "
                "calling when a tank is already overflowing.",
            ]),
            ("How to make sure you're not overpaying", [
                "Get the price confirmed before anyone turns up, in writing where possible, so "
                "there's nothing to negotiate on the day. A contractor who won't give a figure until "
                "they've seen the tank in person is being reasonable if access is genuinely "
                "unclear, but one who refuses to even estimate a range is worth being cautious about.",
                "Asking a couple of local contractors for a price, rather than booking the first "
                "number you find, is the simplest way to tell a fair quote from an inflated one. "
                "That's the whole point of comparing quotes rather than ringing round yourself one "
                "at a time.",
            ]),
        ],
    },
    {
        "slug": "how-often-does-a-septic-tank-need-emptying",
        "title": "How often does a septic tank need emptying?",
        "description": "A plain-English guide to how often septic tanks and cesspits need emptying, "
                        "and what makes the timing different for different households.",
        "sections": [
            ("The short answer", [
                "Most households empty a septic tank every one to three years. A cesspit, which "
                "has no outlet and simply collects everything, fills much faster and often needs "
                "emptying every few months. Neither figure is exact. It depends on tank size, "
                "how many people live in the property, and how much water goes down the drain "
                "day to day.",
            ]),
            ("What actually changes the timing", [
                "A big family uses more water than a couple, so their tank fills faster even with "
                "an identically sized tank. A holiday let or a property with guests coming and "
                "going regularly behaves more like a busy household than its usual occupancy "
                "suggests. Older tanks, or ones that were undersized when installed, also need "
                "attention more often.",
                "Washing machines and dishwashers that aren't water-efficient add to the load. So "
                "does anything flushed that shouldn't be, wet wipes being the most common culprit, "
                "since they don't break down and can fill a tank's solid layer faster than expected.",
            ]),
            ("If you don't know when it was last done", [
                "It happens more often than you'd think, especially with a property bought from "
                "someone else who didn't keep records. The safest move is to get it checked rather "
                "than guess. A contractor can usually tell from the tank's fill level whether it's "
                "overdue, and it costs nothing to ask when you request a quote.",
            ]),
        ],
    },
    {
        "slug": "signs-your-septic-tank-needs-emptying",
        "title": "Signs your septic tank needs emptying",
        "description": "The warning signs that a septic tank or cesspit is overdue for emptying, "
                        "and which ones mean it's worth calling someone out straight away.",
        "sections": [
            ("Slow or gurgling drains", [
                "If water is draining slower than usual throughout the house, not just in one sink, "
                "that's often the first sign. A gurgling sound from the toilet or an unusual smell "
                "coming back up a drain points the same way.",
            ]),
            ("Smell near the tank or soakaway", [
                "A persistent bad smell in the garden near where the tank or drainage field sits, "
                "especially after rain, usually means the tank is fuller than it should be. Patches "
                "of unusually green or soggy grass over the drainage area are a similar signal.",
            ]),
            ("Sewage backing up", [
                "This is the one that needs sorting straight away rather than waiting for a routine "
                "slot. If waste is coming back up through a drain, toilet, or the tank itself is "
                "visibly overflowing, say so clearly when you get in touch. Most contractors treat "
                "this as urgent rather than making you wait in a normal queue.",
            ]),
            ("None of these, but it's been years", [
                "Plenty of tanks get emptied before anything goes visibly wrong, which is the better "
                "way round. If it's simply been a long time since anyone checked, that's reason "
                "enough to get a quote rather than wait for a problem to force the issue.",
            ]),
        ],
    },
    {
        "slug": "septic-tank-vs-cesspit",
        "title": "Septic tank vs cesspit: what's the difference?",
        "description": "The practical difference between a septic tank and a cesspit, "
                        "and why it changes how often each one needs emptying.",
        "sections": [
            ("The basic difference", [
                "A septic tank treats wastewater, settling out solids and letting the liquid drain "
                "away into the ground through a soakaway. A cesspit (sometimes called a cesspool) "
                "has no outlet at all. Everything that goes in stays in until it's pumped out.",
            ]),
            ("Why it matters for emptying", [
                "Because a cesspit holds everything rather than treating and releasing it, it fills "
                "far faster than a septic tank of a similar size, often needing emptying every few "
                "months rather than every year or more. If you're not sure which one your property "
                "has, that's worth finding out before you guess at how often it needs attention.",
            ]),
            ("How to tell which one you've got", [
                "Older rural properties, particularly ones without much garden space for a drainage "
                "field, are more likely to have a cesspit. If emptying seems to be needed unusually "
                "often for the tank's apparent size, that's often the reason. A contractor can "
                "confirm which you have when they come to quote, and it's a reasonable thing to ask "
                "about upfront.",
            ]),
        ],
    },
]


def guide_schema(guide) -> str:
    return f"""<script type="application/ld+json">
{{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "{guide['title']}",
  "description": "{guide['description']}"
}}
</script>"""


def build_guide_page(guide):
    body_html = "".join(
        f'<h2>{heading}</h2>' + "".join(f'<p>{p}</p>' for p in paragraphs)
        for heading, paragraphs in guide["sections"]
    )
    body = f"""
{TOP_BAR}
{header("../")}
<nav class="breadcrumb container" aria-label="Breadcrumb"><a href="../index.html">Home</a> / <a href="../index.html#guides">Guides</a> / {guide['title']}</nav>
<section class="hero">
  <div class="container" style="display:block;">
    <h1>{guide['title']}</h1>
    <p class="lead">{guide['description']}</p>
  </div>
</section>

<section class="band" id="quote">
  <div class="container split">
    <div>
      {body_html}
    </div>
    {lead_form("guide: " + guide['slug'])}
  </div>
</section>

<section>
  <div class="container">
    <h2>More guides</h2>
    <div class="town-list">{"".join(f'<a href="{g["slug"]}.html">{g["title"]}</a>' for g in GUIDES if g["slug"] != guide["slug"])}<a href="../index.html#quote">Get a quote</a></div>
  </div>
</section>

<section class="band">
  <div class="container">
    <h2>Areas we cover</h2>
    <p class="section-intro">A dedicated page for each town, with quotes from a contractor already working nearby.</p>
    <div class="town-list">{"".join(f'<a href="../towns/{t["slug"]}.html">{t["name"]}, {t["county"]}</a>' for t in TOWNS)}</div>
  </div>
</section>
{footer("../")}
"""
    html = HEAD.format(
        title=f"{guide['title']} | {BUSINESS_NAME}",
        description=guide["description"],
        canonical=f"{SITE_DOMAIN_PLACEHOLDER}/guides/{guide['slug']}.html",
        css_path="../",
        schema=guide_schema(guide) + "\n" + breadcrumb_schema([
            ("Home", f"{SITE_DOMAIN_PLACEHOLDER}/"),
            (guide["title"], f"{SITE_DOMAIN_PLACEHOLDER}/guides/{guide['slug']}.html"),
        ]),
    ) + body
    with open(os.path.join(OUT_DIR, "guides", f"{guide['slug']}.html"), "w") as f:
        f.write(html)


INDEXNOW_KEY_FILE = os.path.join(SCRIPT_DIR, "data", "indexnow_key.txt")


def get_or_create_indexnow_key() -> str:
    """
    IndexNow (used by Bing, Yandex, Seznam, Naver) needs a key hosted as a
    plain-text file at the site root matching the key used in submissions.
    No account needed, just this file plus a one-off HTTP POST (see
    submit_indexnow.py). The key is generated once and reused on every
    regenerate, since changing it would break any search engine that
    already validated the previous one.
    """
    if os.path.exists(INDEXNOW_KEY_FILE):
        with open(INDEXNOW_KEY_FILE) as f:
            return f.read().strip()
    key = uuid.uuid4().hex
    os.makedirs(os.path.dirname(INDEXNOW_KEY_FILE), exist_ok=True)
    with open(INDEXNOW_KEY_FILE, "w") as f:
        f.write(key)
    return key


def get_all_urls() -> list:
    return [f"{SITE_DOMAIN_PLACEHOLDER}/"] + [
        f"{SITE_DOMAIN_PLACEHOLDER}/towns/{t['slug']}.html" for t in TOWNS
    ] + [
        f"{SITE_DOMAIN_PLACEHOLDER}/guides/{g['slug']}.html" for g in GUIDES
    ]


def build_seo_files():
    urls = get_all_urls()
    today = date.today().isoformat()
    sitemap_entries = "\n".join(
        f"  <url><loc>{u}</loc><lastmod>{today}</lastmod></url>" for u in urls
    )
    sitemap = (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        f"{sitemap_entries}\n"
        "</urlset>\n"
    )
    with open(os.path.join(OUT_DIR, "sitemap.xml"), "w") as f:
        f.write(sitemap)

    # Allow conventional search crawlers and AI-answer-engine crawlers
    # (GPTBot/ChatGPT, Google-Extended/Gemini, ClaudeBot/Claude, PerplexityBot)
    # explicitly, so the site is eligible to be cited in AI search answers,
    # not just ranked in classic search results.
    robots = f"""User-agent: *
Allow: /

User-agent: GPTBot
Allow: /

User-agent: ChatGPT-User
Allow: /

User-agent: Google-Extended
Allow: /

User-agent: ClaudeBot
Allow: /

User-agent: PerplexityBot
Allow: /

Sitemap: {SITE_DOMAIN_PLACEHOLDER}/sitemap.xml
"""
    with open(os.path.join(OUT_DIR, "robots.txt"), "w") as f:
        f.write(robots)

    # llms.txt is an emerging, not-yet-universal convention some AI crawlers
    # read for a concise, structured summary of a site's purpose and pages —
    # cheap to add, no downside if a given crawler ignores it.
    llms_lines = [f"# {BUSINESS_NAME}", "",
                  "Free referral service matching homeowners and businesses off mains drainage in "
                  "Norfolk, Suffolk and Lincolnshire with licensed, insured septic tank and cesspit "
                  "emptying contractors. Does not carry out the work itself.", "",
                  "## Pages"]
    llms_lines.append(f"- [Home]({SITE_DOMAIN_PLACEHOLDER}/): overview, coverage area, quote request form")
    for t in TOWNS:
        llms_lines.append(
            f"- [{t['name']}, {t['county']}]({SITE_DOMAIN_PLACEHOLDER}/towns/{t['slug']}.html): "
            f"septic tank emptying quotes for {t['name']} and surrounding villages"
        )
    llms_lines.append("")
    llms_lines.append("## Guides")
    for g in GUIDES:
        llms_lines.append(
            f"- [{g['title']}]({SITE_DOMAIN_PLACEHOLDER}/guides/{g['slug']}.html): {g['description']}"
        )
    with open(os.path.join(OUT_DIR, "llms.txt"), "w") as f:
        f.write("\n".join(llms_lines) + "\n")

    indexnow_key = get_or_create_indexnow_key()
    with open(os.path.join(OUT_DIR, f"{indexnow_key}.txt"), "w") as f:
        f.write(indexnow_key)


def build_privacy_page():
    body = f"""
{TOP_BAR}
{header("")}
<section class="hero">
  <div class="container" style="display:block;">
    <h1>Privacy policy</h1>
    <p class="lead">What happens to the details you send us, in plain terms.</p>
  </div>
</section>

<section class="band">
  <div class="container" style="display:block;max-width:720px;">
    <h2>What we collect</h2>
    <p>When you request a quote, we collect your name, phone number, postcode and anything you choose to add about the job. That's all we ask for.</p>

    <h2>What we do with it</h2>
    <p>We pass your details to one licensed contractor who covers your area, so they can call you back with a quote. We don't sell your details to anyone else, and we don't use them for marketing. {BUSINESS_NAME} does not carry out septic tank or cesspit work itself; the contractor you're matched with does.</p>

    <h2>How long we keep it</h2>
    <p>We keep a copy of submitted enquiries for up to 12 months, mainly so we can check a contractor actually followed up. After that it's deleted.</p>

    <h2>Your rights</h2>
    <p>You can ask us what we hold about you, ask us to delete it, or ask us which contractor your details were passed to, at any time. Email <a href="mailto:{LEAD_EMAIL}">{LEAD_EMAIL}</a> and we'll sort it within a few days.</p>

    <h2>Who to contact</h2>
    <p>Any question about this policy: <a href="mailto:{LEAD_EMAIL}">{LEAD_EMAIL}</a>.</p>
  </div>
</section>
{footer()}
"""
    html = HEAD.format(
        title=f"Privacy policy | {BUSINESS_NAME}",
        description=f"How {BUSINESS_NAME} handles the details you submit when requesting a septic tank or cesspit emptying quote.",
        canonical=f"{SITE_DOMAIN_PLACEHOLDER}/privacy.html",
        css_path="",
        schema="",
    ) + body
    with open(os.path.join(OUT_DIR, "privacy.html"), "w") as f:
        f.write(html)


def main():
    os.makedirs(os.path.join(OUT_DIR, "towns"), exist_ok=True)
    os.makedirs(os.path.join(OUT_DIR, "guides"), exist_ok=True)
    shutil.copy(os.path.join(SCRIPT_DIR, "assets", "styles.css"),
                os.path.join(OUT_DIR, "styles.css"))
    with open(os.path.join(OUT_DIR, "CNAME"), "w") as f:
        f.write(CUSTOM_DOMAIN + "\n")
    build_index()
    for town in TOWNS:
        build_town_page(town)
    for guide in GUIDES:
        build_guide_page(guide)
    build_privacy_page()
    build_seo_files()
    print(f"Built index.html + styles.css + {len(TOWNS)} town pages + {len(GUIDES)} guides + "
          f"robots.txt/sitemap.xml/llms.txt in {OUT_DIR}/")


if __name__ == "__main__":
    main()
