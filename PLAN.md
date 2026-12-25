# Septic Tank Emptying — East Anglia: monetization plan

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

## What's already built

`site/` — a working demo site:
- Homepage + 13 town landing pages across Norfolk, Suffolk, Lincolnshire
- Each town page has its own title, meta description, FAQ content,
  and `LocalBusiness` schema markup naming that town
- A lead capture form on every page (name, phone, postcode, tank details)
- Clean, mobile-responsive design, no bloat

**Everything in it is a placeholder**: business name ("Eastern Tank
Services"), phone number (0800 XXX XXXX), and the form's submit
destination. None of this takes real leads yet.

## What you need to do before this takes real leads

These all need your own accounts/card — I didn't and won't do these
for you:

1. **Pick a real business name and check a domain is free** — something
   like `easternsepticservices.co.uk` or similar. A UK `.co.uk` domain
   is typically £5-15/year from any registrar (123-reg, Namecheap, GoDaddy).
2. **Get a phone number** — a simple 03/0800 number from a VoIP provider
   (e.g. a basic plan on 3CX, CallHippo, or even a second SIM) so you
   can track calls separately from your personal number. Not required
   to launch, but recommended from day one so you can tell which page
   drove each call.
3. **Set up a lead form backend** — easiest is a free Formspree account
   (formspree.io), gives you a form ID to paste into every page's
   `action="..."` attribute in `gen_site.py`, then regenerate the site.
   Mailchimp works too if you want it to also build an email list, not
   just notify you of leads.
4. **Buy hosting/deploy** — since this is a static site, it can go on
   Netlify or Vercel's free tier (just drag-and-drop the `site/` folder),
   or any basic shared hosting. No server/database needed.
5. **Set up Google Business Profile** — one per town is not realistic/
   against Google's rules (one listing per real business address), but
   one Business Profile for your actual registered address, with
   service-area settings covering all these towns, helps local rankings
   meaningfully.
6. **Submit to Google Search Console** once live, so pages get indexed
   faster than waiting for organic crawl.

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

## Immediate next steps, in order

1. Decide on a business name, check domain availability yourself
2. Buy the domain (your card, your account)
3. Sign up for Formspree (free), get a form ID, I'll wire it into the
   site and regenerate
4. Deploy to Netlify/Vercel free tier (I can walk you through this —
   no payment needed for the free tier)
5. Call the 3 operators above (or search a couple more in each town)
   to confirm interest and a price *before* spending more time on SEO
6. Once live: submit to Google Search Console, set up Google Business
   Profile, consider a few relevant local backlinks (local directories,
   village Facebook groups, parish council sites sometimes link useful
   local services)
