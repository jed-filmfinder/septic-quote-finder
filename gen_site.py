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

The lead form's `action` is a placeholder until a real destination
(Formspree, FormSubmit, Mailchimp) is wired up — see PLAN.md.
"""

import os
import shutil

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))

BUSINESS_NAME = "Septic Quote Finder"
# Set to a real number once you have one (e.g. a VoIP/call-tracking number),
# then flip SHOW_PHONE to True and regenerate.
SHOW_PHONE = False
PLACEHOLDER_PHONE_DISPLAY = "0800 XXX XXXX"
PLACEHOLDER_PHONE_TEL = "tel:+448000000000"
FORM_ACTION_PLACEHOLDER = "https://formspree.io/f/YOUR_FORM_ID"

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

HEAD = """<!DOCTYPE html>
<html lang="en-GB">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{title}</title>
<meta name="description" content="{description}">
<link rel="stylesheet" href="{css_path}styles.css">
{schema}
</head>
<body>
"""

TOP_BAR = """
<div class="callbar">
  <div class="container">
    <span>Free, no-obligation septic tank &amp; cesspit emptying quotes across East Anglia</span>
    <a href="#quote">Get a quote</a>
  </div>
</div>
"""


def header(root_prefix: str) -> str:
    phone_html = (
        f'<a class="header-phone" href="{PLACEHOLDER_PHONE_TEL}">{PLACEHOLDER_PHONE_DISPLAY}</a>'
        if SHOW_PHONE else
        '<a class="header-phone" href="#quote">Get a quote</a>'
    )
    return f"""
<header class="site">
  <div class="container">
    <a class="logo" href="{root_prefix}index.html">Septic <span>Quote Finder</span></a>
    {phone_html}
  </div>
</header>
"""


def lead_form(context_label: str) -> str:
    return f"""
<div class="lead-form">
  <h3>Get a fast quote</h3>
  <form action="{FORM_ACTION_PLACEHOLDER}" method="POST">
    <label for="name">Name</label>
    <input id="name" name="name" type="text" required>

    <label for="phone">Phone number</label>
    <input id="phone" name="phone" type="tel" required>

    <label for="postcode">Postcode</label>
    <input id="postcode" name="postcode" type="text" required>

    <label for="details">Tank size / what you need (optional)</label>
    <textarea id="details" name="details" placeholder="e.g. 2-bed house, haven't had it emptied in 3 years"></textarea>

    <input type="hidden" name="source_page" value="{context_label}">
    <button type="submit">Request a callback</button>
  </form>
  <p class="note">We'll pass your details to a licensed local contractor who'll call you back within one working day. No obligation.</p>
</div>
"""


def footer() -> str:
    phone_line = f"<p>Call {PLACEHOLDER_PHONE_DISPLAY} &middot; </p>" if SHOW_PHONE else ""
    return f"""
<footer>
  <div class="container">
    <p><strong>{BUSINESS_NAME}</strong> — connecting homeowners with licensed, insured septic tank &amp; cesspit emptying contractors across Norfolk, Suffolk and Lincolnshire.</p>
    {phone_line}
    <p>We don't carry out the work ourselves — we pass your enquiry to a vetted local contractor in your area.</p>
  </div>
</footer>
</body>
</html>
"""


def faq_block(town_name: str) -> str:
    faqs = [
        ("How often does a septic tank need emptying?",
         f"Most homes around {town_name} need their septic tank emptied every 1-3 years, "
         "depending on household size and tank capacity. If you're not sure when yours was "
         "last done, the contractor we connect you with can check and advise."),
        ("How much does septic tank emptying cost?",
         "Price depends on tank size and access. Contractors in our network typically quote a "
         "fixed price before starting work — no surprise call-out fees."),
        ("How quickly can someone come out?",
         f"Contractors covering {town_name} and the surrounding area can often visit within the "
         "same week, sooner for urgent/overflowing tanks — ask when you get your quote."),
        ("Are the contractors licensed?",
         "We only pass enquiries to contractors who hold a valid waste carrier licence and "
         "appropriate insurance. Ask to see their licence number if you'd like to check it yourself."),
    ]
    html = "".join(
        f'<div class="faq-item"><h3>{q}</h3><p>{a}</p></div>' for q, a in faqs
    )
    return html


def town_schema(town) -> str:
    return f"""<script type="application/ld+json">
{{
  "@context": "https://schema.org",
  "@type": "Service",
  "name": "{BUSINESS_NAME}",
  "areaServed": "{town['name']}, {town['county']}",
  "serviceType": "Septic tank and cesspit emptying referral service",
  "description": "Connects homeowners in {town['name']}, {town['county']} with licensed local septic tank and cesspit emptying contractors."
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
    <h1>Find a licensed septic tank &amp; cesspit emptying contractor near you</h1>
    <p class="lead">We connect homeowners and businesses off mains sewage with vetted, licensed local contractors across Norfolk, Suffolk and Lincolnshire — free, no-obligation quotes.</p>
    <div class="hero-cta">
      <a class="btn btn-primary" href="#quote">Get a free quote</a>
    </div>
  </div>
</section>

<section class="alt">
  <div class="container">
    <h2>Areas we cover</h2>
    <p class="section-intro">Dedicated local pages for each town — pick yours for area-specific info, or just request a quote below.</p>
    <div class="town-pill-list">{town_links}</div>
  </div>
</section>

<section>
  <div class="container">
    <h2>Why use Septic Quote Finder</h2>
    <div class="grid-3">
      <div class="card"><h3>Licensed contractors only</h3><p>We only pass enquiries to contractors holding a valid waste carrier licence and insurance.</p></div>
      <div class="card"><h3>Fast response</h3><p>Most enquiries get a callback within one working day.</p></div>
      <div class="card"><h3>Free, no obligation</h3><p>Getting a quote costs nothing and there's no pressure to book.</p></div>
    </div>
  </div>
</section>

<section class="alt" id="quote">
  <div class="container split">
    <div>
      <h2>Not sure if you need emptying?</h2>
      <p>If you've noticed slow drains, odours near the tank, or it's been more than 2 years since your last service, it's worth a quick check. Tell us a little about your setup and we'll pass it to a contractor near you.</p>
    </div>
    {lead_form("homepage")}
  </div>
</section>
{footer()}
"""
    html = HEAD.format(
        title=f"{BUSINESS_NAME} — Septic Tank Emptying Quotes, Norfolk, Suffolk & Lincolnshire",
        description="Free quotes from licensed septic tank and cesspit emptying contractors across Norfolk, Suffolk and Lincolnshire.",
        css_path="",
        schema="",
    ) + body
    with open(os.path.join(OUT_DIR, "index.html"), "w") as f:
        f.write(html)


def build_town_page(town):
    other_towns = [t for t in TOWNS if t["slug"] != town["slug"]][:6]
    other_links = "".join(f'<a href="{t["slug"]}.html">{t["name"]}</a>' for t in other_towns)

    body = f"""
{TOP_BAR}
{header("../")}
<section class="hero">
  <div class="container">
    <h1>Septic Tank Emptying Quotes in {town['name']}, {town['county']}</h1>
    <p class="lead">Free, no-obligation quotes from licensed, insured local contractors covering {town['name']} and the surrounding area.</p>
    <div class="hero-cta">
      <a class="btn btn-primary" href="#quote">Get a free quote</a>
    </div>
  </div>
</section>

<section class="alt">
  <div class="container split">
    <div>
      <h2>Septic tank emptying, {town['name']}</h2>
      <p>If you live in or near {town['name']} and your property isn't connected to mains sewage,
      we'll connect you with a licensed local contractor for septic tank or cesspit emptying,
      covering {town['county']} and the surrounding villages.</p>
      <h2>Frequently asked</h2>
      {faq_block(town['name'])}
    </div>
    {lead_form(town['name'])}
  </div>
</section>

<section>
  <div class="container">
    <h2>Also serving nearby</h2>
    <div class="town-pill-list">{other_links}<a href="../index.html">See all areas</a></div>
  </div>
</section>
{footer()}
"""
    html = HEAD.format(
        title=f"Septic Tank Emptying Quotes {town['name']} | {BUSINESS_NAME}",
        description=f"Free septic tank and cesspit emptying quotes in {town['name']}, {town['county']}. "
                     f"Licensed, insured local contractors.",
        css_path="../",
        schema=town_schema(town),
    ) + body
    with open(os.path.join(OUT_DIR, "towns", f"{town['slug']}.html"), "w") as f:
        f.write(html)


def main():
    os.makedirs(os.path.join(OUT_DIR, "towns"), exist_ok=True)
    shutil.copy(os.path.join(SCRIPT_DIR, "assets", "styles.css"),
                os.path.join(OUT_DIR, "styles.css"))
    build_index()
    for town in TOWNS:
        build_town_page(town)
    print(f"Built index.html + styles.css + {len(TOWNS)} town pages in {OUT_DIR}/")


if __name__ == "__main__":
    main()
