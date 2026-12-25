# Septic Quote Finder: handover and business plan

## Live right now

- **Site:** https://septicquotefinder.co.uk/
- **Code:** https://github.com/jed-filmfinder/septic-quote-finder
- **Cost so far:** £6.99 (domain, 1 year). Everything else is free: hosting (GitHub Pages), lead form backend (FormSubmit), fonts.

The site is a referral service: homeowners off mains drainage in 13 Norfolk/Suffolk/Lincolnshire towns fill in a form, and that enquiry gets forwarded to a real licensed contractor who does the actual work. The site doesn't do the septic tank emptying itself, and doesn't claim to.

Also live: 3 informational guide pages (how often tanks need emptying, warning signs, septic tank vs cesspit), and IndexNow support, which already pinged Bing, Yandex, Seznam and Naver with every page on the site so they don't have to wait to discover it by normal crawling.

**HTTPS note:** the custom domain is pointed correctly and serving over plain HTTP, but GitHub's certificate for it is still provisioning as of this write-up. Usually finishes within a few hours, sometimes up to 24. Nothing to do but wait; I'll switch IndexNow's key location from `http://` to `https://` once it's ready.

## What's left for you to do (in order of urgency)

1. **Check septicquotefinder@gmail.com and click "Activate Form."** FormSubmit sends this the moment the form is first submitted. Until you click it, submitted leads go nowhere. Five seconds, no password needed.
2. **Call the three contractors below and ask if they'd pay for leads.** This is the step that tells you whether the whole plan is worth more of your time, so do it before anything else. Ask roughly: "I run a website that gets enquiries for septic tank emptying around [town]. Would you want first refusal on those, and what would a lead be worth to you?"
   - euroloo: operates across Norfolk, Suffolk, Lincolnshire
   - A.M Waste Management Ltd: based in King's Lynn
   - Bates Environmental Ltd: based near Spalding, Lincolnshire
3. **Add two DNS records in GoDaddy** so `septicquotefinder.co.uk` actually points at the site (domain is bought, but DNS is separate and only you can do it from your GoDaddy account). In GoDaddy's DNS management for the domain, add:
   - Four **A** records, host `@`, pointing to `185.199.108.153`, `185.199.109.153`, `185.199.110.153`, `185.199.111.153`
   - One **CNAME** record, host `www`, pointing to `jed-filmfinder.github.io`
   Takes a few minutes to add, up to a few hours to take effect. Once it's live, the site works at the real domain instead of the github.io address.
4. **Get a tracked phone number once you're getting real enquiries** (not before). Then tell me and I'll switch the site to show it.
5. **Submit the site to Google Search Console** once you're ready to actively start driving traffic. I can walk you through this; it's free and just needs your Google login, which you'd do yourself.

## Business questions I asked myself about this, honestly

**How does it actually make money?**
Two ways, and you'll know which one applies once step 2 above is done. Either you sell individual leads one at a time (roughly £15-40 each, paid when a contractor wants that specific enquiry), or once a contractor trusts that leads are real and convert, you move to a flat monthly retainer (roughly £150-400/month) for exclusive access to enquiries from their area. The retainer is the better long-term deal, but no contractor will agree to one until they've seen a handful of real leads turn into real jobs.

**What does this actually cost to run, ongoing?**
As built right now: £0/month. GitHub Pages hosting is free indefinitely. FormSubmit is free indefinitely. The only cost that exists is the domain, if you buy one, at roughly £8-10/year. If you later want a tracked phone number, that's typically £5-15/month depending on provider. There's no server, database, or subscription software anywhere in this setup.

**What could make this fail?**
Three honest risks, roughly in order of likelihood. First, the search volume might be lower in practice than our research suggested; Checkatrade and other directories already rank for this term nationally, so a brand-new site may take months rather than weeks to get meaningful traffic, and in the worst case, traffic might stay too thin to matter. Second, contractors might not actually want to pay for leads, either because word-of-mouth already keeps them busy or because they're skeptical of an unproven source; step 2 above exists specifically to find this out before you invest more time. Third, Google's AI Overviews and similar features increasingly answer "how do I find a septic tank contractor" directly in search results without sending a click anywhere, which squeezes traffic to all small informational sites, not just this one; the SEO and llms.txt work done here is a hedge against that but not a guarantee.

**Is this actually a sound, legitimate business, or does it just look like one?**
It's a legitimate referral/lead-generation model used across many UK trades (this is literally what Checkatrade, MyBuilder, and Bark are at larger scale). The site is built to be honest about what it is: a referral service, not a claimed septic operator, with no fake phone numbers, no fabricated reviews, and no false licensing claims. That honesty is also a long-term asset, since misleading visitors would eventually damage search rankings and any operator relationship once discovered.

**Does it scale, or is this a one-off?**
It scales in two directions, and both reuse the same `gen_site.py` generator script, so neither needs rebuilding from scratch. Geographically: once this proves out, the same niche (septic tank emptying) can be relaunched for other rural regions with thin online competition, like mid-Wales, North Yorkshire, or the Lincolnshire Wolds, each as its own small site or added as more town pages here. By niche: the exact playbook (find a real demand/supply gap, build an honest SEO-optimized site, sell the leads to an existing local operator) is reusable for other trades entirely. Scaffolding hire around Barrow-in-Furness came up as a promising next candidate in our earlier research, since the contractors there had thin, dated web presences.

**What's the realistic timeline?**
It's Christmas week, so expect nothing to happen until the new year regardless of how good the site is; search volume for home-maintenance services dips over the holidays, and Google needs time to trust and index a brand-new site either way. Weeks 1-2 of January: the site gets indexed, maybe a handful of visits, possibly zero real leads yet. Weeks 3-6: if it's working at all, leads start trickling in, enough to approach a contractor with real evidence. Month 2-3: if a contractor confirms leads convert to paid jobs, that's when a retainer conversation makes sense. A realistic "this is working" outcome by month 2-3 is low hundreds of pounds a month from one niche/region, not thousands; the crane-hire story from the podcast is a best case, not a typical one.

## What's technically in the repo, if you want to look

- `gen_site.py`: regenerates the whole site. Edit `TOWNS` to add/remove areas, edit the copy functions to change wording, then run `python gen_site.py` and `git push` to redeploy. GitHub Pages rebuilds automatically within about a minute of every push.
- `assets/styles.css`: the design system (colors, fonts, layout). Copied into `docs/styles.css` automatically on every generate, so always edit the one in `assets/`, not `docs/`.
- `docs/`: the actual generated site GitHub Pages serves. Never hand-edit files in here directly; they get overwritten the next time `gen_site.py` runs.
- `data/`, `demand.py`, `supply.py`, `find_opportunities.py`: the original research tooling used to find this niche, kept for when you're ready to research the next one.
