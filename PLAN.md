# Septic Tank Emptying — East Anglia: monetization plan

## Current status (live now)

**Live site:** https://jed-filmfinder.github.io/septic-quote-finder/
**Code:** https://github.com/jed-filmfinder/septic-quote-finder

Deployed via GitHub Pages — free, no domain or hosting account needed
yet. Positioned honestly as a referral/quote-comparison service (we
connect homeowners with licensed contractors), not as a claimed septic
operator, since no such licensed entity exists yet. No phone number is
shown publicly yet — a fake one would fail real callers, so it's
hidden until a real tracked number exists (see next steps).

## The honest version of what we found

This is **not** a zero-competition Laredo-crane situation. Checkatrade
already runs a national directory with per-town septic tank emptying
pages, including for small places like Diss and King's Lynn. That's
real, established competition for the same search terms.

What makes it still worth doing:
- Checkatrade's town pages are visibly thin — one we checked had
  unfilled price-template placeholders, several towns showed only 1-4
  generic listings, and the content reads as scaled/templated, not
  locally written
- No dedicated niche site is out-SEO-ing them in these specific rural
  markets — the gap is "weak incumbent," not "no incumbent"
- The service itself fits the model well: regulated (real barrier to
  entry — waste carrier licensing), recurring (every 1-3 years, so
  repeat demand), high-ticket enough (£150-£300+ per visit per our
  research) that a lead is worth real money to an operator, and tied
  to a durable fact (homes off mains sewage don't change)

Treat this as a **realistic, defensible niche**, not a guaranteed
instant win. Expect weeks to rank, not the "calls within a week" of
the podcast's example — that story is the best case, not the typical
case, even when the underlying gap is real.

## What's already built and live

`docs/` (served by GitHub Pages) — a working, publicly accessible site:
- Homepage + 13 town landing pages across Norfolk, Suffolk, Lincolnshire
- Each town page has its own title, meta description, FAQ content,
  and schema markup naming that town
- A lead capture form on every page (name, phone, postcode, tank details)
- Clean, mobile-responsive design, honest copy: positioned as a
  referral/quote-comparison service connecting homeowners with
  licensed local contractors — it doesn't claim to be a licensed
  operator itself, since it isn't one
- Repo: regenerate anytime with `python gen_site.py` after editing
  `data` in `gen_site.py` or styling in `assets/styles.css`, then
  `git add -A && git commit && git push` — Pages rebuilds automatically

**Still a placeholder:** the lead form's submit destination
(`FORM_ACTION_PLACEHOLDER` in `gen_site.py`) doesn't go anywhere real
yet — submissions will currently fail. No phone number is shown
publicly (intentionally — a fake one would fail real callers).

## What you need to do before this takes real leads

These need your own email/account/card — I didn't and won't do these
for you:

1. **Give me an email address you want leads sent to** (can be a new
   dedicated inbox, doesn't have to be your main one) and I'll wire
   the form up via FormSubmit.co — free, no account signup, just a
   one-click confirmation link that'll land in that inbox on the first
   test submission.
2. **Pick a real business name and check a domain is free** — something
   like `septicquotefinder.co.uk` or similar. A UK `.co.uk` domain is
   typically £5-15/year from any registrar (123-reg, Namecheap, GoDaddy).
   Once bought, point its DNS at GitHub Pages (I can give exact records)
   or just keep the free `github.io` URL for now — works fine for testing.
3. **Get a phone number** — a simple 03/0800 number from a VoIP provider
   (e.g. a basic plan on 3CX, CallHippo, or even a second SIM) so you
   can track calls separately from your personal number. Once you have
   one, tell me and I'll flip `SHOW_PHONE = True` in `gen_site.py` and
   redeploy.
4. **Set up Google Business Profile** — one per town isn't realistic
   (against Google's one-listing-per-address rule), but one profile
   for your actual registered address, with service-area settings
   covering all these towns, helps local rankings meaningfully.
5. **Submit the site to Google Search Console** once the form works,
   so pages get indexed faster than waiting for organic crawl — this
   I can walk you through, no cost.

## Finding operators to sell the leads to

From research tonight, these are real, named operators already active
in the area — potential buyers for leads, not competitors to copy:

- **euroloo** — operates across Norfolk, Suffolk, Lincolnshire, says
  established 2003, advertises next-day service
- **A.M Waste Management Ltd** — King's Lynn-based, covers Norfolk/
  Cambridgeshire/Lincolnshire/Suffolk, Checkatrade member
- **Bates Environmental Ltd** — Donington, near Spalding, described as
  a leading independent sewage treatment specialist in Lincolnshire,
  has done council tender work

**The pitch, once the site is live and getting some traffic:**
"I run a site ranking for septic tank emptying across these Norfolk/
Suffolk/Lincolnshire towns. I'm getting inquiries I can't fulfil
myself — want first refusal on leads from [town] for £X/lead or
£X/month flat for exclusive access?" Start with a small number of
real leads before asking for a retainer — you need proof the leads
convert before anyone pays a flat monthly fee.

## Pricing to charge

Rough UK benchmarks for a lead this specific (named, phone-verified,
real postcode, stated need): **£15-40 per lead** for a service this
regulated/high-ticket, or **£150-400/month flat** for exclusive access
to one town/region once volume is proven. Start low to get the first
operator relationship going, raise it once you have a track record of
real jobs converting.

## Realistic timeline and revenue expectations

It's Christmas week — expect genuinely nothing to happen until the new
year, both because search volume for home-maintenance services dips
over the holidays and because Google needs time to index and trust a
brand-new site regardless of season. A realistic path:

- **Weeks 1-2 (Jan):** site indexed, form wired up, maybe a handful of
  organic visits, 0-2 real leads if any — this is the validation phase
- **Weeks 3-6:** if ranking starts improving (check Search Console),
  leads should start trickling in, a few per week across all 13 towns
  combined — this is when you approach operators with real leads to sell
- **Month 2-3:** if operators confirm leads convert to real jobs, move
  from one-off per-lead sales to a flat monthly retainer with 1-2 of them
- **Realistic monthly revenue once working:** a handful of leads a week
  at £20-30 each, or one or two £200-300/month retainers, is a realistic
  "working" outcome for one niche/region — think low hundreds of pounds
  a month to start, not thousands. The crane-hire story is a best case,
  not a typical one.

**Does this plan actually work?** The mechanism is sound (real, thin
competition in a real niche with real demand) but it is not guaranteed —
the two things that could kill it are (a) this specific niche turning
out to have less real search volume than our research suggests once
you check actual numbers in Keyword Planner, or (b) operators not
actually wanting to pay for leads because they're already at capacity
from word-of-mouth. Step 2 below (calling operators before investing
more time) is specifically there to catch (b) early and cheaply.

## Expanding to other niches once this works

If septic tank emptying in East Anglia proves out (real leads, an
operator willing to pay), the same `gen_site.py` generator is reusable:
swap `TOWNS` for a different region, change the FAQ/copy content for a
different trade, and the whole SEO/lead-gen machinery (schema markup,
per-town pages, lead form) carries over. Good next candidates from our
earlier research: scaffolding hire (Barrow-in-Furness/Cumbria showed
thin, weak-web-presence competition), or septic tank emptying in other
rural regions (Lincolnshire Wolds, North Yorkshire, mid-Wales) — same
niche, new geography, proven playbook.

## Immediate next steps, in order

1. **Tell me an email address for leads** — unblocks the form today, no
   cost, no account creation on your end beyond clicking one confirmation link
2. **Call the 3 operators above** (or a couple more per town) to confirm
   interest and a realistic price *before* spending more time on SEO —
   this validates the whole plan cheaply, before any more build effort
3. Decide on a business name / domain, buy it when ready (optional —
   the free `github.io` URL works for testing and even initial traffic)
4. Get a phone number once you're ready to track calls
5. Set up Google Search Console + Google Business Profile once the
   form is wired up and you're ready to start driving real traffic
