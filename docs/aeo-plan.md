# AEO Plan — AiA (2 weeks)

## Plan overview
- Duration: 2 weeks. Day 1 = Monday 16 Nov 2026. Final review = Monday 30 Nov 2026.
- Pass condition: meet every goal by its due date. A goal that is missed or falls below its bar counts as not met.

## Goal 1: AEO visibility baseline (Google AI answers + ChatGPT)
**Due:** Thursday 19 Nov 2026
**Task:** Set up a repeatable way to measure where AiA stands in Google AI answers and ChatGPT, then share the baseline.
**Bar:**
- Covers both channels: how visible AiA is, how it compares with competitors, and how much traffic and conversion AEO brings in.
- Every number can be traced back to raw data.
- Someone else can re-run it from my documentation. Proven by a second run before Monday 30 Nov.

## Goal 2: Major AEO opportunities identified
**Due:** Monday 23 Nov 2026
**Task:** Present the biggest AEO opportunities for AiA, ranked, with a recommendation on where to start.
**Bar:**
- Every opportunity is backed by my baseline data, not generic AEO best practice.
- In the review, I can explain why the sources cited today win, and why my proposed action would change that.
**Approval:** Rohan approves which opportunities go into Goal 3 by Tuesday 24 Nov 2026.

## Goal 3: Execution on 2 AEO opportunities
**Due:** Monday 30 Nov 2026
**Task:** Ship two of the approved opportunities.
**Bar:**
- Both are live by Monday 30 Nov. A draft or plan does not count.
- Before/after measurement is set up for both.
- Citation lift is checked after 30 days and does NOT decide this PIP.

## Working rule (from user, 13 Nov)
Ask before any paid call (treg/cloro, Ahrefs units), any write/change (Supabase, n8n, Ahrefs, treg), or any batch run. State expected cost first.

## Decisions so far (Goal 1)
- Capture: cloro via treg.to. ChatGPT = `cloro.ai-search.chatgpt.scrape` (web interface); AIO = `cloro.google.serp.organic` with AI Overview. Tested by user, works.
- Runs: ChatGPT 10 runs per prompt, AIO 5 runs per keyword.
- Backbone: existing n8n + Supabase (AI Accountant project). Ahrefs Standard is too limited (300 checks/mo).
- Competitor set v1 (locked 13 Nov):
  - Share of voice: AiA (`AI Accountant` case-sensitive, `aiaccountant.com`), Vyapar TaxOne (aliases: Vyapar TaxOne, TaxOne, Suvit),
    Tally AI (only Docs by Ira / TallyPrime AI / Tally described doing AI work), Hisabkitab, GSTHero, VouchrIt.
  - Context (reported separately): Tally (all mentions).
  - Watchlist (reported separately): Nanonets, Cashflo, Provi AI, Qosh AI, Zoho Books.
- Prompts v1 (locked 13 Nov): the existing 100 tracked prompts in Supabase `public.prompts` (chatgpt_track = true and is_active = true).
- Drop cloro `searchQueries` option (returned empty in the pilot).
- Cadence: full baseline run every 4th day (~$4.20/run, ~$32/mo); dashboard tabs: ChatGPT | Google AIO | Traffic & Conversions | Runs/Raw data.
- Keywords v1 DRAFT (13 Nov): /home/user/aeo-keywords-v1-draft.csv, 100 keywords (88 buyer-intent across 8 topics + 12 informational).
  Sources: Ahrefs (AiA + TaxOne/GSTHero/Hisabkitab/Tally AI organic keywords, India; seed-term ideas) + GSC India 90d.
  Live cloro check: 99/100 show an AI Overview in India. Awaiting approval.
- Keywords v1 (draft 13 Nov, awaiting approval): /home/user/keywords-v1.csv, 100 keywords (84 buyer / 16 informational),
  sources: Ahrefs organic keywords (AiA, TaxOne, GSTHero, Hisabkitab, Tally /ai-for-business/, VouchrIt; IN), Ahrefs Keywords Explorer seeds, GSC 90-day India queries.
  AIO check 13 Nov (cloro, IN, 1 run): 97/100 show an AIO. Raw: scratchpad/keywords/aio/.
- Cadence: full run every 4 days from anchor Wed 18 Nov; tabs Overview / ChatGPT / AI Overviews / Traffic & conversions / Runs.
- Open: approve keyword list; GA4 connection in treg; treg cost check (batch of 101 AIO calls cost $0.56 vs $0.28 list).

## Key dates
| Date | Milestone |
|---|---|
| Mon 16 Nov | Day 1 |
| Thu 19 Nov | Goal 1 due |
| Mon 23 Nov | Goal 2 due |
| Tue 24 Nov | Rohan approves the Goal 3 opportunities |
| Before Mon 30 Nov | Second run of the Goal 1 baseline by someone else |
| Mon 30 Nov | Goal 3 due + final review |

## Tracking config (updated 17 Nov 2026)
- Every run (scheduled every 4 days from 18 Nov 06:00 IST, or manual): prompts v2 (89 = 86 unbranded + 3 branded) x 4 ChatGPT runs = 356 answers;
  keywords v1 (100) x 4 AIO captures = 400. Competitors v1.
- Branded prompts are captured but excluded from headline, share of voice and topic metrics.
- Cost per run ~ $0.71 ChatGPT + ~$1.12 AIO = ~$1.83; ~7.5 runs/month = ~$14/month (excl. possible treg reservation issue).

## Prompt list v3 live (16 Nov 2026)
- Second audit of prompts v2 against aiaccountant.com + help docs, Profound / SE Ranking / Omnius / Averi guidance, GSC India 90d and fresh India autocomplete.
- v3 = 82 prompts: 71 unbranded (headline + share of voice), 6 competitor comparison, 5 own brand (both reported separately). Keys P001-P071, C001-C006, B001-B005.
- From v2: 55 kept (15 reworded), 34 dropped (off-category, duplicates, artefact evidence); 27 new. Files: /home/user/prompts-v3/.
- Supabase: aeo_prompts list_version 'v3'; aeo_create_run default prompt list = v3 (4 runs each = 328 answers, 284 headline; ~$0.66 ChatGPT per run). v2 kept in the table, unused.
- Open: add Riko AI to competitor watchlist? (seen in India autocomplete "riko ai for tally").

## Prompt list v4 live (17 Nov 2026)
- Team rules: (1) keep prompts that compete with Tally's Docs by Ira; (2) remove only what Tally does easily and is widely known for (new-release features stay);
  (3) product only, no virtual accounting / virtual CFO services.
- v4 = v3 minus 24 (3 Tally-native, 6 accounting-software category, 10 services, 5 with no route to AiA) plus 17 new (13 unbranded, 4 competitor incl. 2 Docs by Ira).
- v4 = 75 prompts: 62 unbranded, 8 competitor comparison, 5 own brand. 4 runs each = 300 answers per run, 248 in the headline. ~$0.60 ChatGPT per run.
- Supabase: aeo_prompts list_version 'v4'; aeo_create_run default = v4. v3 kept, unused. Files: /home/user/prompts-v4/.
- Keyword list (Google AIO) reviewed with the same rules, NOT changed: 35 of 100 flagged, see /home/user/prompts-v4/keywords-review.csv. Awaiting decision.

## Wording + keyword list v2 (17 Nov 2026, later)
- Prompts v4 reworded in place (no run had used v4): short, informal wording the way people in India type into a chatbot, e.g. "AI agent for tally prime?".
  Earlier full-sentence wording kept in aeo_prompts.prompt_text_formal. Still 75 prompts (62 unbranded, 8 competitor, 5 own brand).
- Keywords v2 live: v1 minus 35 (19 accounting-software category, 6 services, 3 basic Tally how-tos, 7 software AiA does not sell) plus 28 new product keywords
  (Tally AI, invoice/bank to Tally, Docs by Ira, AI GST reconciliation, CA AI tools, OCR). 93 keywords: 78 buyer, 15 informational.
  All 28 new keywords showed an AI Overview in a 17 Nov check (AiA cited on 10); raw captures in scratchpad v4/kwaio. aeo_create_run default keyword list = v2.
- Per run: 300 ChatGPT answers (~$0.60) + 372 Google captures (~$1.04) = ~$1.64. treg balance $10.32 on 17 Nov; cloro AIO now charged at list price ($0.0028).
- Selection caveat: the new keywords come from queries where AiA already gets Search Console impressions, so the buyer citation rate will sit higher than the pilot's and is not comparable with it.

## First baseline run started (17 Nov 2026, 17:13 IST)
- Run R20261117-M1 (manual): prompts v4 (75 x 4 = 300 answers), keywords v2 (93 x 4 = 372 captures), competitors v1.
- Started from the Claude session with /home/user/aeo-runner/run_batch.py because the n8n treg credential is not yet added. The script calls the same
  Supabase queue functions and the same cloro request bodies as n8n workflow 9jZMztEJIPSHacM7. Log: /home/user/aeo-runner/run_R20261117-M1.log.
- Schedule anchor moved from 18 Nov to 21 Nov (n8n node + aeo_ensure_scheduled_run default) so the cadence stays every 4 days from the first run: 21, 25, 29 Nov.
- n8n workflow still inactive: needs Header Auth credential "treg AEO token (X-Treg-Token)" on the 3 treg nodes, then Activate.

## First baseline run complete (17 Nov 2026, 17:30 IST)
- R20261117-M1: 300/300 ChatGPT answers, 372/372 Google captures, 0 failed, 0 retried, ~17 minutes. Cost $1.64 (treg balance $10.32 -> $8.68).
- ChatGPT (62 unbranded prompts, 248 answers): AiA mentioned 4.4% (11 answers, CI 2.5-7.8%), aiaccountant.com cited 13.7% (34, CI 10.0-18.6%),
  5 of 62 prompts mention AiA. Share of voice (mentions): Tally AI 59.8%, Vyapar TaxOne 26.1%, AiA 12.0%, GSTHero 2.2%.
- Google (78 buyer keywords, 312 captures): AI Overview shown 99.7%; AiA cited 24.8% (CI 20.3-29.8%), 21 of 78 keywords. All 93 keywords: 27.8%. Informational: 43.3%.
  Share of voice (citations): AiA 55.7%, Vyapar TaxOne 20.0%, Tally AI 11.4%, Hisabkitab 10.8%, GSTHero 2.2%.
- Measurement fix: "AI Accountant" is also a generic phrase. The text rule flagged 18 unbranded answers; a manual read found 7 were not the brand
  (6 generic, 1 a different product "Your AI Accountant"). New table aeo_gpt_mention_reviews holds a verdict + reason per flagged answer and
  aeo_gpt_mentions_v ignores 'not_brand' rows. Raw rule gave 7.3%; reviewed figure is 4.4%. Every future run needs the same review (manual or automated).
  Not reviewed: 3 flagged answers in the competitor group (outside the headline). Google "named" matches all coincide with a citation (45 of 45).

## Dashboard speed (17 Nov 2026)
- Cause: every page view recomputed brand matching and source parsing over all raw captures (Overview 17-20 s, ChatGPT 8 s, AI Overviews 24 s).
- Fix: 10 materialized views (aeo_gpt_*_mv, aeo_aio_*_mv) hold the computed results; dashboard reads them. Refreshed by aeo_refresh_dashboard()
  when a run finishes (inside aeo_housekeeping) and when a brand-mention verdict changes (trigger). Full refresh took 30 s with 2 runs; it grows with each run.
  Live views (_v) remain the source of truth and are what the dashboard's raw-data arrows open.
- Also: page queries run in parallel; Vercel function region moved to Mumbai (bom1), next to the database. Pages now ~0.6-0.8 s.
- Overview hang (it hung on 7 of 8 requests in one check): database queries were left stuck mid-protocol on the pooled connection, and everything queued behind them.
  Fix in lib/db.js: one query at a time per server instance, a 5 s timeout per query, and on a timeout or dropped connection the client is discarded and the
  query retried once on a new connection. After the fix 10 of 10 requests returned in under 1 s. Exact trigger not proven (parallel queries and/or paused serverless instances).

## "Ask Claude" links (17 Nov 2026)
- The Supabase arrows on the dashboard are replaced by a Claude mark (hover: "Ask Claude to explain it!"). Each links to /api/ask?k=<kind>&run=<run>&id=<id>,
  which builds a short prompt (metric, definition, the numbers behind it, the SQL for the raw rows, a closing "Raw data:" line) and redirects to claude.ai/new?q=...
  Code: lib/ask.js, app/api/ask/route.js. Add &show=1 to see the prompt text instead of redirecting.
- Only aggregated figures go into the prompt. The link opens in whichever Claude account the browser is signed in to; the raw rows are only reachable if that
  account has a Supabase connector for the AI Accountant project. HubSpot contact rows keep their direct HubSpot arrow.
- Updated same day: each prompt now carries the actual source rows behind the figure (ChatGPT answer excerpts, cited pages, per-keyword results,
  GA4 rows, HubSpot contact rows by ID) and tells Claude to end with a "Source data" table of those rows plus where they come from. The dashboard link
  is no longer used as the source. Prompts are capped at 5,400 characters; when a figure has more rows than fit, the first N are included and labelled "first N of M".

## Dashboard redesign (17 Nov 2026)
- app/globals.css rewritten as a shadcn/ui-style token system (background, card, muted, border, primary, radius, shadow) in plain CSS, no new dependencies.
  Brand rules applied: white canvas, black/grey content, Helvetica Neue, accent #314DD0 used only for AiA's own data (bars, trend line). Competitor bars are neutral grey.
- Tabs-style navigation, bordered cards with soft shadow, sentence-case stat tiles, lighter tables, black buttons, thin bars (10px, rounded data end).
- Fixed: Claude mark overflowing the stat tile when the label was a long unbreakable word. Weekly GA4 chart is now one bar per week with the ChatGPT share as a label.
- Previous stylesheet kept at scratchpad/globals.before-shadcn.css (not durable).

## Chart audit after the redesign (17 Nov 2026)
- Share and rate bars (share of voice, brand mention/named rates) now use a fixed 0-100% scale, so bar length equals the percentage. Before, the largest bar filled the track.
- Zero values draw no bar (a sliver was drawn before). Each bar row has a hover title with the exact value.
- Weekly GA4 sessions: two-colour stacked bar restored (ChatGPT #10a37f, other assistants #eb6834), legend added, 2px gap between segments.
  The pair passes the dataviz palette validator (colour-blind separation, contrast >= 3:1 on white); dark-mode pair #199e70 / #d95926 also passes.
- Trend charts: with one run the 95% range is drawn as a whisker with its two values; the shaded band appears from the second run. Axis labels show one decimal on small ranges.
- AiA = accent blue in every brand chart; competitors neutral grey (#8c8c8c); context / watchlist brands are labelled in the "all tracked brands" charts.
- HubSpot weekly chart: bar = broad count, label shows broad and strict.

## n8n orchestrator live (17 Nov 2026, 23:32 IST)
- Workflow 9jZMztEJIPSHacM7 published (active). treg credential "treg AEO token (X-Treg-Token)" (id yren7AzvIcM00bMu) attached to the 3 treg nodes; header name fixed to `X-Treg-Token`.
- Verified with one free status poll from n8n (HTTP 200, cost 0, task from R20261117-M1 returned, so same treg team). Temp test workflow eo6nBwlwZp0uSdzV archived.
- First scheduled run: Sat 21 Nov 06:00 IST, then 25 and 29 Nov. Until then the 10-minute ticks find nothing to do.

## Second run via n8n + two n8n fixes (18 Nov 2026)
- Run R20261118-M1 started 10:45 IST through the n8n manual trigger (user approved, ~$1.64). First full run through n8n.
- Found: Postgres credential "GEO Project" pointed to an empty Neon DB, so every tick since publishing had failed ("function does not exist"). All 9 Postgres nodes now use "Supabase Marketing Postgres" (jT5HbtTib30mNnOa), verified read-only to hold the aeo_* objects. Yesterday's "live" status was wrong on this point; only the treg credential had been tested.
- Found: treg returns HTTP 429 money_admission_timeout ("queue busy, nothing charged") when 10 calls are sent at once. Batching lowered (submit 2, SERP 3, poll 5 at a time); new 'busy' action in aeo_gpt_apply / aeo_aio_apply requeues without using an attempt (migration aeo_apply_busy_action); Classify nodes map 429 to 'busy'.
- Temp n8n workflows archived: eo6nBwlwZp0uSdzV, GRD5stmiRLXLvp3W.

## Run R20261118-M1 result (18 Nov 2026, via n8n, 10:45–11:31 IST)
- 300/300 ChatGPT answers, 372/372 Google captures, 0 failed. Cost $1.65 (balance $8.68 -> $7.03).
- ChatGPT unbranded (248 answers): AiA named 9 = 3.6% (CI 1.9–6.8) after manual review (13 regex matches, 4 generic "AI Accountant" marked not_brand); cited 29 = 11.7%; named on 5 of 62 prompts.
- Google buyer (312 captures): AiA cited 24.0% (CI 19.5–29.0), 21 of 78 keywords; all keywords 27.6%; AI Overview shown 99.0%.
- All differences vs R20261117-M1 are inside the 95% ranges (noise).
- Open: generic-phrase review is still manual per run; scheduled runs show the uncorrected mention rate until reviewed.
- GSC Generative AI export: user uploaded Chart.csv (18/05–15/11/2026, 1,545,694 impressions). Upload route now merges duplicate pages; top-pages table uses latest Pages upload only.

## Dashboard tooltips (18 Nov 2026)
- Library: @radix-ui/react-tooltip. Components in components/info.js (Info = "i" icon, Term = dotted-underline word, Hint = tab tooltip).
- All wording lives in lib/glossary.js. Rule: "body" has no run-dependent numbers or claims; "now" is built from the page's own DB rows, so it updates every run.
- Also today: dd/mm/yyyy dates, latest week first, HubSpot "Open in HubSpot" copy-link button, GSC upload merges duplicate pages.

## "Trigger a run" button and re-run prompt (18 Nov 2026)
- Navbar button opens a popup (Radix Dialog, components/run-dialog.js) with the re-run prompt, "Open in Claude" (claude.ai/new?q=) and "Copy prompt". Figures in the popup come from /api/run-prompt (last finished run), nothing hard-coded.
- Prompt: lib/runprompt.js. It contains no numbers; Claude calls DB functions (migration aeo_run_from_prompt):
  aeo_run_trigger (guards: no second run while one is running; max 3 runs per 24 h), aeo_run_report (ChatGPT / Google / traffic results, each with source links),
  aeo_mentions_to_review + aeo_review_mentions (brand-name check, one batch insert), aeo_run_estimate, aeo_usd_per_credit (0.0004; update if treg pricing changes).
- Source links: /api/src?k=<key>&run=<run> redirects to the Supabase SQL editor with the query filled in (lib/links.js SRC).
- Not tested end to end in a fresh Claude chat (cannot be done from this session); aeo_run_trigger tested in a rolled-back transaction.

## GA4 key events and the free-trial journey (18 Nov 2026)
- GA4 key events in property 485726418 (16/08-13/11/2026): Lead_submit 297 (fires only on /thank-you-page), page_view 69 (config oddity), purchase 5. AI sources: 0.
- Tracking gap: the /free-trial form redirects to /thank-you, so Lead_submit never fires for it (356 form_submit events there site-wide). The app is not in this GA4 property, so in-app sign-ups are invisible.
- Journey of human AI sessions (same period): 545 sessions -> 43 viewed /free-trial (7.9%; site average 1.7%) -> 15 started the form -> 6 submitted. 6 = HubSpot strict AI contacts.
- Table aeo_ga4_ai_journey + view aeo_ga4_ai_journey_v (migration aeo_ga4_ai_journey). Pull script: /home/user/aeo-runner/ga4_journey.py <start> <end> prints the upsert SQL. Not automated; refresh with the GA4 sessions pull.
- Traffic tab: "Key events" column removed; "Viewed free trial / Started form / Submitted form" added per assistant.

## AEO funnel on Overview (18 Nov 2026)
- View aeo_funnel_monthly_v (Dec 2025 -> current month): Google AI impressions (GSC export), ChatGPT named / Google cited (runs), visits (GA4), leads, deals, won (HubSpot).
- New tables: aeo_ga4_ai_monthly (script aeo-runner/ga4_monthly.py, free GA4 pull, loaded 2025-11 -> 17/11/2026), aeo_hubspot_ai_leads_monthly, aeo_hubspot_ai_deals_monthly (HubSpot grouped queries, counts only, snapshot 18/11/2026; refresh is manual).
- Definitions: lead = contact with hs_analytics_source = AI_REFERRALS (strict) or utm_source containing an AI assistant (utm). Deal = AiA pipeline 106069137 deal whose original source is AI_REFERRALS or whose contact has an AI utm_source. Won = stage Payment Done or Churned.
- Totals Dec 2025-Nov 2026: 3,212 visits, 105 leads (53 strict), 75 deals, 2 won; 1,545,694 Google AI impressions since 18/05/2026. HubSpot holds 106 AI-attributed contacts all time (the Traffic tab list only covers 27 since 15/08).
- Old "Traffic & conversions from AI" tile row on Overview replaced by the funnel.
- Pending user approval: HubSpot dynamic segment "AEO | AI-sourced contacts" (filter previews 106 contacts) for the "Open in HubSpot" link (HUBSPOT_AI_SEGMENT_URL in lib/links.js).
- Not included: Ahrefs Brand Radar history (different method, API units), revenue (deal amounts mostly empty).

## Experiment E20261118-GEMINI-AIO (18 Nov 2026)
- 93 keywords x 1 on Google AIO and Gemini (India). 186/186 collected, $0.48. Table aeo_experiment_captures; views aeo_exp_citations_v, aeo_exp_brand_flags_v; runner aeo-runner/exp_gemini_aio.py.
- AiA cited: Google 25/93 (26.9%), Gemini 11/93 (11.8%). Buyer: 20/78 vs 7/78. Named (all genuine brand uses): 11 vs 9.
- Same keywords? both 6, Google only 19, Gemini only 5, neither 63 -> overlap 20% (kappa ~0.20). For reference Google vs itself (2 samples, run R20261118-M1): 93% overlap.
- Sources: Google 7.6 per answer, Gemini 3.8 (10 Gemini answers with none). Per-keyword domain overlap: avg Jaccard 0.15; 19 of 83 keywords share no domain. Google leans on youtube.com (61), reddit, linkedin; Gemini does not.
- Conclusion: not interchangeable; Gemini cannot stand in for Google AIO.

## HubSpot links on the funnel (18 Nov 2026)
- Leads: user's saved contact view https://app-na2.hubspot.com/contacts/39668252/objects/0-1/views/358103130/list (105).
- Deals: user-created deal segment "AEO | AI-sourced deals (AiA pipeline)", list 2179, dynamic, access EVERYONE, 75 members = dashboard figure. Link uses /objectLists/2179/filters.
- This session's HubSpot connection cannot create segments (missing cms.membership.access_groups.write).
- AI leads by "Which Accounting tool do you use?": tally 56, both 8, others 21, zoho 1, blank 19. Tally/both = 64 (57 of them have a deal). Proposed as a "Tally leads" stage; user has not decided.

## Overview restructured (18 Nov 2026)
- Three numbered questions: 1 Are we visible (ChatGPT / Google cards: one headline rate, change-vs-previous-run pill, two supporting facts, rank + share bars vs direct competitors); 2 Does it bring visitors and customers (Google AI impressions kept apart from the trackable chain Visits -> Leads -> Deals -> Won, HubSpot links, assistants as bars); 3 How is it trending (four small monthly column charts + collapsible table).
- Colour rules: accent blue = AiA only; grey = competitors and neutral marks; green/red only on the change pill and always with icon + words; engine cards lost their coloured top borders (Google blue clashed with AiA blue).
- Followed the dataviz skill: stat tiles instead of one-bar charts, single-hue columns, selective labels (latest month + peak), hover on every bar, table twin, proportional figures on big numbers.
- Previous Overview saved at scratchpad page.before-restructure.js.

## Traffic tab contact list aligned with the funnel (18 Nov 2026)
- Was 27 (load of 14 Nov, contacts created since 15/08 only). Now 105, created since 01/12/2025: same rule and period as the funnel's Leads.
- Loaded with HubSpot grouped queries keyed by contact ID (no names/emails/phones returned or stored); assembled from the session transcript and upserted via REST (pull_id hubspot-2026-11-18).
- View aeo_hubspot_ai_contacts_v: strict or utm rule only, latest pull only. One row from the old load (587941311180) no longer matches in HubSpot and drops out; row kept in the table.
- Lifecycle of the 105: Opportunity 39, Lead 31, Customer (AiA) 8, MQL (AiA VA) 7, MQL (GAds) 6, Discard (AIA) 6, SQL (AiA) 5, Discard (VA) 2, High Intent (AiA) 1.
- Open point: 8 leads are at lifecycle "Customer (AiA)" while the funnel's Won counts 2 (deal stage Payment Done or Churned).

## Funnel "Won" switched to lifecycle customers (18 Nov 2026, user chose option B)
- Won = AI-sourced leads with lifecycle stage Customer (AiA), by lead-created month: 8 (Jan 1, Feb 1, Mar 2, Jul 1, Aug 3). Link: user's saved view .../views/358105553/list.
- Before: 2 = deals at Payment Done or Churned.
- The 8 customers each have exactly one deal; those deals sit at Payment Done 1, Churned 1, Closed lost 2, Nurture 2, High Intent 1, CS Parked 1. So for 6 of 8 the contact says Customer while the deal is not at a paid stage. 4 of the 8 were created by the app integration. Open question for the HubSpot owner: what sets lifecycle Customer (AiA)?
- Check on the 8 customers: date entered "Customer (AiA)" is 4 to 50 days after the lead was created for 5 of them, same or next day for 3. So the stage is mostly reached through a sales process, not set at sign-up. 8 = ever became a customer; by current deal stage only 1 is at Payment Done.

## HubSpot links restyled + assistant logos (18 Nov 2026)
- HubSpot links in the funnel: accent colour, underlined, out-arrow; tooltips cut to the heading only.
- components/assistant.js: one map of assistant ids -> name + logo, used on Overview (assistant bars, funnel group labels), Traffic (assistant table, tiers, contact list), page titles of ChatGPT / Google tabs, list sections.
- Logos added: gemini.svg, perplexity.svg (from the simple-icons set). No Microsoft Copilot logo in that set, so Copilot shows a neutral "C" badge.

## Competitor read: The Prompting Company (19 Nov 2026) — input for Goal 2
- Source pages saved in scratchpad tpc/ (homepage, pricing, 3 case studies, 5 blog posts, research "How personal agents choose", Radar, benchmarks, /agents sitemap).
- Their loop = ours + a content engine: ~100 long-tail buyer prompts x 4 engines daily -> share of voice -> read cited URLs -> publish one answer page per buyer question on the brand's own domain -> re-measure twice a week.
- Scale: Magic Patterns 300+ pages in ~4 months (17.3% -> 46.0% share of voice, 9 in 10 pages cited). Their own site: 638 pages under /agents/ (May-Nov 2026), types explainer / FAQ / solution recommendation / listicle / decision guide / comparison.
- Page template: question as title, direct answer first, key takeaways, why it fits, capabilities, proof links, buyer considerations, FAQ; ~1,200 words.
- Research worth reusing: "shortlisted is not picked"; context flips the pick (Canva default, Adobe 41/41 when pro output is named); agents cite price 43%, reviews 30%, brand name <1%; Claude reads the live web, Codex relies on training memory.
- Caveats: vendor case studies without controls; mass AI pages carry quality/spam risk; personal-agent study is US consumer shopping.

## Experiment: "lost search terms = lost AEO ground?" (19 Nov 2026, team suggestion, not on dashboard)
- Data: Search Console via treg `google-search-console.performance` (free; sc-domain:aiaccountant.com), six monthly windows 17/05-16/11/2026 (W1..W6), query / page / query+page; GA4 organic by month; GSC Generative AI daily export; run R20261118-M1. Raw pulls + scripts in scratchpad gsc/, gsc_pull.py, gsc_an1-3.py, ga4_org.py.
- Site: impressions 1,452,949 (W1) -> 724,117 (W6), clicks 9,331 -> 8,630 (peak 18,726 in W3). GA4 organic sessions May 12,098, Aug 21,619, Oct 12,352.
- 72% of query-level impression loss = 3 head terms on /blog/best-accounting-software-for-small-businesses-in-india ("accounting software" 656,666 -> 18,022, 99.6% desktop, ~100 -> 27 clicks; position 8.5 -> 10.9). Page clicks 620 -> 321. Same page = 411,329 of 1,545,694 Google AI impressions.
- /blog/suvit-alternative: 45k-85k impressions and 170-224 clicks a month -> 0 since ~1 Aug; page is live, indexed, in sitemap, crawled 12/11. Cause not found.
- /blog/ai-accounting-software-india-guide-2 now 301s to the listicle; its clicks were brand searches that now land on the homepage (not a real loss).
- SEO vs AEO: weekly Google AI impressions vs search impressions r = 0.28 (0.08 without the head term). AI impressions 244,440 (W1, from 18/05) -> 196,160 (W6, to 15/11).
- Tracked Google keywords (93): search impressions down 30%+ = 17, cited 34/66 (51.5%); up 30%+ = 19, cited 37/75 (49.3%); the other 57 = 31/228 (13.6%). No AEO history before 17/11, so "lost" AEO cannot be measured.
- The 25-prompt step was not run (paid; 46 of 75 tracked ChatGPT prompts already cover the five topics).
- Search Console MCP connector: 2 free pulls left until 01/12; use the treg route instead.

## Buyer situations from HubSpot (19 Nov 2026) — input for situation prompts (not added to bank, not run)
- Grouped counts only (no PII). Customers = contacts with lifecycle "Customer (AiA)" (3190983394), 1,067. Paid = AiA pipeline deals closed won (Payment Done, Ready for Renewal, Renewal Done, Acquired), 369.
- Tool (861 answered): Tally 794 (92%), Tally+Zoho 52 (6%), Zoho Books 8, others 7.
- Who (347 answered): business owner 215 (62%), finance team 70 (20%), CA firm 55 (16%). Paid deals (61 answered): owner 45, finance team 9, CA firm 7. Discard (AIA) mix for contrast: owner 50%, CA firm 27%, finance team 19%.
- Accounting team size (759 answered): 1-3 334 (44%), 3-5 175 (23%), 5-10 127 (17%), 10+ 88 (12%), 0 35 (5%).
- Pain point on paid deals (186): manual data entry 88, ledger categorisation 35, reconciliation 29, GST/TDS 11.
- Industry is thin: 100 customers have a company industry (about a third manufacturing-type); number_of_clients is empty for customers.
- Observation: tracked ChatGPT prompts lean to CA / generic wording; none is phrased from a business owner with a small accounts team on Tally.
- 10 situation prompts drafted in chat (6 owner, 2 finance team, 2 CA firm); report them as a separate group from the baseline.

## Prompt bank change (19 Nov 2026, approved by user)
- Added 10 situation prompts to list v4 as S001-S010 (prompt_group unbranded, persona = Business owner x6 / Finance team x2 / CA firm x2, change_note says where each came from).
- v4 is now 85 active prompts (72 unbranded, 8 competitor, 5 own_brand) = 340 ChatGPT answers per run, up from 75 / 300. First run to include them: scheduled 21/11/2026.
- Consequence accepted by user: runs R20261117-M1 and R20261118-M1 used 62 unbranded prompts; later runs use 72, so the headline rate is not like-for-like across that boundary. To compare, filter out prompt_key like 'S%'.
- User may later delete the 18/11 run and the test run; nothing deleted yet.

## Gemini + Perplexity tracking added (19 Nov 2026)
- Same prompt list (v4, 85 prompts) now asked on Gemini and Perplexity in every run, 4 answers per prompt, country IN.
  - Gemini: treg cloro.ai-search.gemini.scrape (live interface, $0.0024 per answer, about 30 s each).
  - Perplexity: treg dataforseo.x.ai-optimization-perplexity-llm-responses-live, model sonar with web search, web_search_country_iso_code IN (about $0.006 per answer). This is the API model, not a capture of the perplexity.ai app.
- DB: table aeo_engines (samples, claim_per_tick, is_active per assistant), queue aeo_llm_captures (ids from 10,000,001), functions aeo_claim_llm, aeo_llm_apply_json; aeo_create_run and aeo_housekeeping cover the new rows.
- Base matviews aeo_asst_citations_mv and aeo_asst_mentions_mv hold every assistant's sources and brand mentions; aeo_asst_*_mv are the per-assistant metrics. aeo_gpt_citations_v / aeo_gpt_mentions_v now read from them (same columns, same numbers; original parsing kept as aeo_gpt_citations_raw_v). Refresh of the assistant part went from about 60-120 s to 1 s.
- Brand-name check (aeo_mentions_to_review) and the run report (key gemini_and_perplexity) cover all three; reviews table no longer has a foreign key to aeo_gpt_captures.
- Gemini text: Markdown link URLs are stripped before the brand check, so a link to our site alone does not count as "named".
- n8n workflow 9jZMztEJIPSHacM7: 8 new nodes (claim, treg call, classify, record for each assistant), published. Verified with test run T20261119-LLM (3 prompts x 1 answer x 2 assistants, 6 of 6 collected, $0.025).
- Dashboard: new /assistants page (cards per assistant = comparison and selector; compare-all view; one-assistant detail). /chatgpt redirects to it. Nav tab renamed "AI assistants". Overview card shows all three once a run has collected them. Runs tab shows Gemini and Perplexity counts and cost.
- Cost per run now about $4.53 (was $1.65), about 130 minutes. treg balance $6.52 on 19/11: enough for the 21/11 run only.
- Not done: "Ask Claude" links for Gemini and Perplexity figures; funnel table still shows ChatGPT named only.

## Answers per prompt set to 3 (19 Nov 2026, user decision)
- aeo_engines.samples = 3 for chatgpt, gemini, perplexity; aeo_create_run now reads ChatGPT's count from there too (test runs can still pass fewer). Google stays at 4 searches per keyword.
- Next run: 255 answers per assistant (85 prompts x 3), 372 Google searches, about $3.66 (ChatGPT 0.51, Gemini 0.61, Perplexity 1.49, Google 1.04), about 100 minutes.
- Runs of 17/11 and 18/11 used 4 answers per prompt, so their likely range is slightly narrower than later runs.

## Run R20261119-M1 (19 Nov 2026): first run with Gemini and Perplexity, 3 answers per prompt, 85 prompts
- Collected 255 / 255 / 255 answers (ChatGPT / Gemini / Perplexity) and 372 Google searches, 0 failed, 107 minutes, $3.70.
- Named (unbranded, 216 answers each): ChatGPT 13 (6.0%), Gemini 40 (18.5%), Perplexity 34 (15.7%). Cited: 29 (13.4%), 34 (15.7%), 44 (20.4%). Prompts naming AiA: 9, 22, 12 of 72.
- Like-for-like on the original 62 prompts: ChatGPT 9 of 186 (4.8%; 18/11 was 9 of 248 = 3.6%). Situation prompts (S001-S010): ChatGPT 4 of 30, Gemini 9 of 30, Perplexity 18 of 30.
- Google buyer keywords: 84 of 312 (26.9%), 23 of 78 keywords; within normal variation of 18/11 (23.9%).
- Brand-name check: 91 mentions read, 87 brand, 4 not (generic phrase x2, Zeni's and Pilot's "AI Accountant").
- Fixes made during this run:
  - Finalise step failed: the dashboard refresh inside aeo_housekeeping exceeded the 2 minute statement limit, so the run stayed "running". Finalised by hand. Google views now read from base matviews too (aeo_aio_citations_base_mv, aeo_aio_capture_flags_base_mv, aeo_aio_mentions_base_mv; raw parsing kept in *_raw_v). Full refresh now 3 s (was 120 s+).
  - Gemini source chips ([page title](url)) are removed from the text used for the brand check; 6 answers had been counted as "named" only because a cited page title ends in "- AI Accountant".

## North-star visibility metric chosen: "Recommends us with a link" (20 Nov 2026)
- User goal restated: one AI visibility metric that drives visits and leads, shown with HubSpot data on the Overview; then measure how changes in it move visits and leads.
- Evidence (free pulls): 
  - HubSpot, 53 strict AI leads by first page seen: homepage 23, product / demo / free-trial pages 12, blog 14, free tools 4. So 35 of 53 (66%) first landed on the homepage or a product page.
  - GA4 01/05-18/11/2026, 1,618 AI sessions, 44 viewed /free-trial. Free-trial view rate by landing page type: product / company pages 6.9% (11 of 159), free tools 4.3% (8 of 186), homepage 3.1% (13 of 414), blog / guides 1.4% (9 of 634).
  - 545 AI visits 16/08-13/11: 330 landed on a page our runs saw cited, 57 "(not set)", 158 on pages our prompts never surface.
- Metric: share of unbranded answers that name AI Accountant as a product AND link to aiaccountant.com (view aeo_asst_recommended_v). Run R20261119-M1: ChatGPT 8 of 216 (3.7%), Gemini 17 (7.9%), Perplexity 24 (11.1%). ChatGPT earlier runs: 6 of 248 on 17/11 and 18/11.
- Overview band 1: assistants card is now one table per assistant: recommends us with a link -> visits sent -> leads. Named / cited / share of voice stay on the AI assistants page.
- Not proven yet: three runs cannot show that moving the metric moves leads. Open: ChatGPT homepage visits may partly come from people who already know the brand and ask about it by name.
- Measurement plan proposed (not built): weekly GA4 visits by assistant to homepage + product pages, HubSpot leads by assistant with first page, metric pooled over the runs in each period; before / after around each Goal 3 change, per prompt group and per linked page. Needs GA4 and HubSpot refresh automated.

## Dashboard rebuilt around the one figure (20 Nov 2026, user request)
- Goal stated by user: everyone can see where the key AEO metric is today and how it relates to visits and conversions. Free hand on visualisation.
- AI assistants page (/assistants) is now one view, no per-assistant sub-pages:
  1. chain table per assistant: recommends us with a link (rate, count, likely range) -> on how many questions -> visits sent -> leads -> leads per 100 visits
  2. two line charts side by side in the same three colours: recommendation rate per run, and weekly visits per assistant (GA4)
  3. which questions get us recommended (per assistant x/n), who else gets recommended with a link, which of our pages they link to with the AI visits each page got
  4. collapsed: most-cited websites per assistant
- Colours per assistant (validated with the dataviz skill script, light and dark): ChatGPT #10a37f / #199e70, Gemini #6250d6 / #9085e9, Perplexity #eb6834 / #d95926. CSS vars --asst-*.
- New: components/multi-trend.js (multi-series line chart with legend, end labels, crosshair tooltip), views aeo_asst_our_pages_v and aeo_ga4_ai_landing_path_v.
- Google AI Overviews page: two tiles only (AI Overviews that link to us on buyer keywords; times we appeared, 28 days from the Search Console export), trend + who Google links to, keyword table; topics and cited websites collapsed. States plainly that Google reports no clicks.
- Traffic page: three tiles (visits, viewed free trial, leads); "By assistant" table now starts with the recommendation rate; weekly chart uses the same three-colour lines.
- Overview month table: "ChatGPT named" column removed.
- Removed from view (data still in the database): named rate, cited rate and share of voice tiles, per-assistant topic tables, volume-weighted / named / AIO-shown / informational tiles on the Google page.
- Not changed: the "Trigger a run" report still reports named and cited; Lists and Runs tabs.

## Why 86 ChatGPT leads but 5 form submissions (20 Nov 2026)
- Different periods: 86 leads are 02/12/2025-16/11/2026; the form steps on the Traffic page are GA4 16/08-13/11/2026 only. In those same days ChatGPT leads = 23.
- Of those 23: 5 have ChatGPT as HubSpot's first source (matches the 5 free-trial form submissions in GA4); 13 were created by a connected system ("OFFLINE / integration"), with no website form; 5 came through direct / organic / paid sessions carrying the chatgpt utm tag.
- All 46 ChatGPT "utm only" leads over the year: 30 integration-created (HubSpot integration ids 223580 x11, 33710650 x11, 601416 x7, 182676 x1), 7 direct, 5 organic, 3 paid, 1 added by hand. What those integrations are is NOT known (to ask the HubSpot owner); likely product sign-up or a booking tool.
- HubSpot first-conversion form for strict AI leads (53): "Book a demo" forms 42, free-trial form 5, Tally automation landing form 4, others 2. GA4 Aug-Nov shows no /book-a-demo page views from AI visitors, only /free-trial (43) and /thank-you (10): the sign-up page appears to have changed from book-a-demo to free-trial around August.
- Traffic page: form columns renamed "free-trial form"; new column "Leads, same days" with the split (from a website visit / without a website form).
- Open question for the user: should the 30 integration-created contacts count as AI leads at all.

## Context from user (20 Nov 2026): the sign-up page changed
- /book-a-demo was the page most organic leads came through; it was replaced by /free-trial. GA4 shows the switch on 13/08/2026 (13/08: 24 vs 10 sessions; from 14/08 only /free-trial). /book-a-demo had 1,268-2,072 sessions a month from Dec 2025 to Jul 2026.
- So before 13/08/2026 the lead form is "Book a demo"; after it, the free-trial form. This is why 42 of 53 strict AI leads show "Book a demo" as first conversion.
- ga4_journey.py and ga4_monthly.py now count either page as the sign-up page (regex /(free-trial|book-a-demo)/?, which excludes /book-a-demo-va). aeo_ga4_ai_monthly has NOT been reloaded yet, so its free_trial_sessions for months before August are still 0 until the next load.

## HubSpot "Contact Source" (property contact_source) for AI leads (20 Nov 2026)
- The 30 ChatGPT-tagged contacts created by a connected system, by Contact Source and by HubSpot "Record source detail":
  - website tool - bank statement converter 9, website tool - gstin bulk validator 2 -> all 11 via "hs-neon-pbi" (integration id 33710650, created 24/10-16/11/2026) [corrected 20/11: ids were swapped in the first note]
  - korefi-homepage 17 -> 11 via n8n.cloud (id 223580, Feb-Apr 2026), 6 via revenuehero (id 601416, Aug-Oct 2026)
  - va-book-a-demo 1 (revenuehero), brand ads 1 (jotform, id 182676)
- All ChatGPT-tagged contacts since 01/12/2025 (76): korefi-homepage 63, website tool 11, brand ads 1, va-book-a-demo 1.
- Strict AI-referral contacts (53): korefi-homepage 42, tally automation 4, wa bot - organic 4, pmax free trial 1, va-book-a-demo 1, blank 1. No website-tool contacts among them.
- So 11 of the 86 ChatGPT leads are free-tool sign-ups, not demo or free-trial requests. Open: whether to count them as leads, and whether VA-service contacts (va-book-a-demo) belong in AiA figures.

## Do "website tool" contacts reach deals? (20 Nov 2026)
- Correction to an earlier chat answer: the 11 ChatGPT website-tool leads are the newest batch (hs-neon-pbi, 24/10-16/11/2026), all still lifecycle Lead with no deal. The Feb-Apr batch (n8n.cloud, korefi-homepage) is the one with 1 customer and 2 opportunities.
- All contacts with Contact Source "website tool - ..." : 289. By tool: gst late fees 97, gstin bulk validator 78, bank statement converter 59, maharashtra pt calculator 27, mca fees calculator 12, karnataka pt calculator 6, e-invoice applicability checker 4, invoice splitter 2, image to excel 2, advance tax 1, labour welfare fund 1.
- 277 of the 289 were created in Oct (114) and Nov (163) 2026, so the capture is about a month old.
- Of those 277: 273 are Lead with no deal; 4 have a deal (stages High Intent, Demo Conducted, Nurture, Engaged; one is lifecycle Customer (AiA)).
- All 289: lifecycle Lead 273, Opportunity 4, Customer (AiA) 3, Customer 2, Discard 2, Opportunity (Meta) 2, others 3. 16 contact-deal links in total (13 in the AiA pipeline).

## Leads and deals per website tool (HubSpot contact_source, 20 Nov 2026)
tool | contacts | contacts with a deal | AiA pipeline deals | other deals
- GST late fees | 97 | 2 | 2 (No-Show 2) | 0
- GSTIN bulk validator | 78 | 4 | 2 (Discard 1, Nurture 1) | 2 (Inward Forex, closed won)
- Bank statement converter | 59 | 7 | 8 (Nurture 2, Yet to reach out 1, Closed lost 1, High Intent 1, Demo Conducted 1, Engaged 1, Renewal Done 1) | 0
- Maharashtra PT calculator | 27 | 0 | 0 | 0
- MCA fees calculator | 12 | 1 | 0 | 1 (Virtual Accounting, DNP 2)
- Karnataka PT calculator | 6 | 1 | 1 (CS Parked) | 0
- e-Invoice applicability checker 4, Invoice splitter 2, Image to Excel 2, Advance tax calculator 1, Labour welfare fund calculator 1 | no deals
Totals: 289 contacts, 15 with a deal, 16 deals (13 AiA, 2 Inward Forex, 1 Virtual Accounting). Lifecycle Customer (AiA): 3 (bank statement converter 2, Karnataka PT 1).

## Prompt bank: 5 Search Console gap prompts added (20 Nov 2026, user request)
- v4 now 90 active prompts. Added P085 "best accounting software for small business in india?", P086 "top 10 accounting software in india", P087 "is there an AI extension for tally prime?", P088 "best tally add-on tools for accountants?" (unbranded) and C011 "vyapar taxone pricing?" (competitor). change_note and source_query record the search term each came from.
- Unbranded prompts 72 -> 76; per run 270 answers per assistant (90 x 3). First run to include them: 21/11/2026.
- The two Google keyword gaps (small-business accounting software, Suvit / Vyapar TaxOne alternative) were not added.

## RULE: website-tool sign-ups are not leads (user decision, 20 Nov 2026)
- Any HubSpot contact whose Contact Source (property contact_source) starts with "Website tool" is excluded from AI leads everywhere on the dashboard.
- How it is enforced: aeo_hubspot_ai_contacts has a contact_source column; the view aeo_hubspot_ai_contacts_v drops rows matching ^\s*website tool (case-insensitive). aeo_hubspot_ai_leads_monthly is now a VIEW built from that contacts view (the hand-loaded table is kept as aeo_hubspot_ai_leads_monthly_loaded), and aeo_funnel_monthly_v reads the view. So the Overview, AI assistants and Traffic pages all follow the rule with no separate load.
- EVERY future HubSpot pull into aeo_hubspot_ai_contacts MUST include contact_source for each row, otherwise new tool sign-ups slip back in.
- Effect today: 11 rows excluded (9 bank statement converter, 2 GSTIN bulk validator, all ChatGPT-tagged, created 24/10-16/11/2026). AI leads 105 -> 94; ChatGPT 86 -> 75. Deals (75) and won (8) unchanged: none of the 11 had a deal.
- Not covered: the HubSpot saved views behind the "HubSpot" links still include them (HubSpot shows 105); aeo_hubspot_ai_deals_monthly is still loaded by hand, so a future tool sign-up with a deal would need excluding in that pull too.

## AI assistants page: tabs and question side panel (20 Nov 2026, user request)
- Tabs under the page head: All assistants | ChatGPT | Gemini | Perplexity (/assistants?engine=...). A single-assistant tab shows the same sections filtered to that assistant; "All" keeps the three-colour comparison.
- Clicking a question in "Which questions get us recommended" opens a right-side panel (components/prompt-panel.js, data from /api/prompt-sources?run=&prompt=): the question, x of n answers recommending us per assistant, then every cited page grouped as Our pages / Competitors' pages (by brand) / Other websites (top 25), with per-assistant counts. On a single-assistant tab the panel shows that assistant only.
- Side panel restructured (20 Nov 2026, user feedback "cluttered"): one section per assistant (ChatGPT, Gemini, Perplexity). In each: "Our pages" as plain links, then "Competitors' pages" (a competitor with 3+ pages gets its own labelled group showing 3 with the rest folded; others listed together), then a folded "Other websites (n)". Page titles and per-assistant counts removed.
- Side panel (20 Nov 2026): "Competitors' pages" replaced by "Cited pages" = every non-AiA page, competitors tagged "Competitor · <brand>"; assistant logos added to section headers.
- Google AI Overviews page: every tracked keyword is clickable and opens the same kind of panel (KeywordPanel in components/prompt-panel.js, data from /api/keyword-sources?run=&keyword=): x of n searches with an AI Overview linked to us, Our pages, Cited pages. YouTube results show the video title, a "Video" tag and link to the video (with its timestamp where Google gave one).
- Side panels restyled (20 Nov 2026): each cited page is a row with the site's favicon (Google favicon service, letter fallback), domain in bold with an arrow, the address underneath, and a label on the right ("Video", or the competitor's name in amber). Applies to both the assistants and the Google keyword panels.

## 20 Nov 2026: Build audit against 16 AEO vendors and independent research

Verdict: keep the build. No rebuild, no bought tool. Fix the items below; none changes what is collected.

Where the build matches or beats the vendors
- Live-interface capture for ChatGPT, Gemini and Google (Profound, Peec, Promptwatch, Gauge, Brandlight all argue API output differs from what users see).
- 3 answers per prompt per run with likely ranges. Vendors run 1 answer per prompt per day (Profound, Peec, AirOps, Promptwatch, Gauge) or weekly (AthenaHQ, Brandlight); only Evertune repeats (100 per prompt) and only it promises ranges.
- HubSpot leads and deals tied in. Most vendors stop at GA4 referral visits; none shows visibility predicting pipeline.
- "Recommends us with a link" (named and linked): no vendor ships it; AirOps research supports it (28% of answers have a brand both named and cited; those brands are 40% likelier to reappear).
- Cost about $3.85 a run (about $30 a month) against $295 to $599 a month for entry plans.

Measured on our own data today
- Unbranded prompt count changed across runs: 62 (17/11), 62 (18/11), 72 (19/11); next run 76. Trend is not like for like.
- Likely ranges are computed per answer; answers to one prompt move together. Recomputed by prompt for R20261119-M1: ChatGPT +/-3.1 pts (shown 2.5), Gemini +/-4.4 (3.6), Perplexity +/-7.3 (4.2).
- Perplexity: all 8 recommending prompts were 3 of 3, the other 64 were 0 of 3. The repeats add nothing there.
- GA4 16/08 to 13/11: ChatGPT 356 visits, Gemini 113, Perplexity 40, Claude 36 (Claude is untracked).
- robots.txt allows GPTBot, OAI-SearchBot, ChatGPT-User, ClaudeBot; llms.txt exists; site is on Webflow (no raw server logs).
- treg has no live-interface Perplexity capture; Google AI Mode capture exists (cloro.google.serp.ai_mode, $0.0024).

Recommended fixes, in order
1. Freeze prompt bank v4 from the 21/11 run; trend from there or on common prompts only; changes only at a logged monthly review.
2. Compute likely ranges by prompt, not by answer.
3. Read the metric on a rolling 4 runs, not run to run.
4. Label Perplexity as API (not the app); consider 1 answer per prompt there.
5. Add branded search (Search Console) as a second outcome; add "How did you hear about us?" to the free-trial form.
6. Change log for Goal 3 (date, URL, target prompts) plus untouched control prompts.
7. Dashboard code into GitHub; automate GA4 and HubSpot refresh; rotate pasted keys.

Not worth copying now: Claude tracking (API only, about $6.60 a run), server-log tracking (Webflow), prompt-volume panels, position and sentiment scores, 100 answers per prompt. Google AI Mode is cheap (about $0.90 a run) but cannot be tied to visits; later.

Market note: of the 8 YC startups, Bear, Lapis, Mimos and Anvil left the category, Relixir's team moved to a new company, AthenaHQ was acquired. Tracking is a commodity; the value is in execution (steps 4 to 6).

## 20 Nov 2026: Branded search added as a second outcome

Why: many people who see a brand in an AI answer do not click a link in it; they search the name later (Similarweb: 56% arrived through search). Referral visits alone undercount.

Definition
- Source: Search Console, web search, India only, queries matching "ai ?accountant". India is used because CTR there is about 59% (people looking for us); outside India the phrase is mostly generic (CTR about 15%).
- Counted as branded: the name alone or with a word such as login, pricing, Tally, app, company. 30,476 impressions and 18,824 clicks from 20/07/2025 to 18/11/2026.
- Left out: generic uses (jobs, salary, course, certified, plural "accountants", best/top lists; 1,159 impressions) and machine-style queries (site: operators, "evaluate ai accountant on ..."; 380 impressions).
- Typical level: 500 to 680 searches a week, 250 to 390 clicks.

Build
- Table aeo_gsc_brand_daily (date, query, clicks, impressions, position); loader aeo_gsc_brand_apply_json(jsonb); views aeo_gsc_brand_daily_v (adds kind: brand, generic, machine) and aeo_gsc_brand_weekly_v.
- n8n workflow nMIdflcAIshTmYxT "AEO Baseline v1 | Branded search from Search Console (daily)": 07:30 daily, last 14 days, free via treg, published. First run loaded 154 rows.
- Dashboard: Overview band 2 "Is AI visibility moving the outcomes?" (components/chain-trend.js): three weekly charts on one shared timeline: recommends us with a link (per assistant), visits from AI assistants, searches for our name. Bands renumbered (Traffic 3, Trends 4).

Open
- GA4 daily visits are still loaded by hand (to 13/11/2026), so chart 2 lags until that is automated.
- Branded search also moves with ads, events, outreach and word of mouth; it is a sign, not proof.

## 20 Nov 2026: Branded search folded into Trends; weekly timeline moved

- Overview: the separate section "Is AI visibility moving the outcomes?" is removed. Trends (now section 3) has six monthly charts read as a chain: ChatGPT recommends us with a link, visits from AI assistants, searches for our name on Google, leads, deals, Google AI impressions. The monthly table has the two new columns.
- AI assistants page: the two side-by-side charts (rate per run, weekly visits) are replaced by one weekly timeline of three stacked charts on a shared axis: recommends us with a link, visits sent (same colour per assistant), searches for our name. Each weekly rate pools every run of that week.
- Charts draw complete weeks only. The table also shows incomplete weeks, marked "so far" (week in progress) or "part week" (data started mid-week).
- Code now lives in GitHub (10xkorefi-creator/aeo-aia, public); dashboard edits are made in the repository copy and deployed from there.

## 22 Nov 2026: Dashboard redesign around "what moved since the last run"

Critique of the old design
- No page showed change since the previous run; every figure was a snapshot.
- The same figures were repeated on several pages (visits and leads per assistant on three pages, the weekly visits chart on two, Google AI impressions on four).
- One table row mixed periods: a rate from one run next to 12 months of visits and leads.
- Jargon (tiers, strict, segment, opp/SQL) and long tables that were mostly zeros (76 questions, 78 keywords, 94 contacts).

What each page is now
- Overview: (1) one card per tracked surface (ChatGPT, Gemini, Perplexity, Google AI Overviews) with the rate, a run-by-run line, and the change since the previous run with a verdict (real rise, real drop, no real change); a "What moved" list of questions and keywords won or lost. (2) "What it brought": visits, leads, deals, customers, and four monthly charts (visits, searches for our name, leads, deals).
- AI assistants: the same cards per assistant, the weekly timeline (recommended, visited, searched for), the questions where we are recommended with new/lost markers, the gap collapsed underneath, competitors, our linked pages, most-cited websites.
- Google AI Overviews: link rate card with change, appearances in the last 28 days against the 28 before, link rate per run, appearances per week, buyer keywords that link to us with new/lost markers, the gap and informational keywords collapsed, competitors, most-cited websites, our most-shown pages.
- Visits & leads (was Traffic & conversions): three totals, one table by assistant (visits, viewed free trial, submitted form, leads), leads by assistant, landing pages, the full lead list collapsed.
- Runs & raw data: now also holds "how fresh each source is" and the Search Console upload.

Removed
- Overview: the assistant table that mixed periods, the Google competitor bars, the Google AI impressions box in the funnel, "which assistants send them", the Google AI impressions and Google cited columns.
- AI assistants: visits, leads and leads-per-100-visits columns; the question id and page type columns.
- Google: keyword id and segment columns, the by-topic table.
- Visits & leads: the recommendation column, engaged share, form-started column, the lead split, the automated-traffic row (now a footnote), the weekly visits chart (kept on AI assistants), the tier table, contacts per week.

How change is judged (lib/change.js)
- Like for like: only questions or keywords asked in both runs are compared.
- Per question, this run's rate minus the previous run's; the change is the average of those differences. It is "real" only if larger than 1.96 times its standard error (paired test by question, which also handles answers to one question moving together).
- A question counts as won or lost only when it went from 0 to at least half of the answers, or the reverse. Single-answer flips are ignored.
- Run of 21/11 against 19/11: ChatGPT +0.9 pts, Gemini -2.8, Google +0.3 (none real); Perplexity +6.5 (real rise).

Automation
- New n8n workflow pmr82SL5aFzeAV7B "AEO Baseline v1 | Google Analytics, AI visits (daily)", 07:40 daily, published: four free Google Analytics reports via treg, loaded by aeo_ga4_refresh_json (daily visits replace by day; monthly visits upsert; free-trial journey for 16/08/2026 to yesterday). First run loaded to 21/11/2026.
- Still by hand: HubSpot leads and deals (last pulled 18/11/2026) and the Google AI report upload.

## 22 Nov 2026: Why Perplexity rose 6.5 points with no AEO work

- On the 72 questions asked in both runs (19/11 and 21/11): 24 then 38 answers recommended us. 6 questions moved up, none down. Four went from 0 of 3 to 3 of 3 (P028, P083, S007, S010), two from 0 to 1 of 3 (P050, S001).
- Cause is on Perplexity's side: for those questions its search returned our pages that it had not returned two days earlier (for example three bank-reconciliation blog posts for P028; /gst-recon and the GST product page for P083). Answers linking to aiaccountant.com: 44 then 69 of 216. Model (sonar) and sources per answer (10.0) were unchanged.
- Perplexity gives the same result for all 3 answers to a question (every count is a multiple of 3), so a question moves as a block and one changed search result moves the rate by 1.4 points.
- The label "real rise" overstated it. The test shows the move is larger than re-asking noise; it cannot show that it lasts or that we caused it. With two Perplexity runs the normal day-to-day swing is unknown.
- Dashboard wording changed: "real rise" / "real drop" are now "rise, to confirm in the next run" / "drop, to confirm in the next run". Rule for reading: treat a change as lasting only if the next run stays at the new level.

## 22 Nov 2026: Likely range now worked out by question

- aeo_asst_recommended_v: the range is a Wilson interval on "effective answers" (answers divided by the design effect between questions), not on the raw answer count. New column effective_answers. With no recommended answers the number of questions is used.
- Run of 21/11: ChatGPT 5.3%, likely 2.4% to 11.3% (was 3.0 to 9.0); Gemini 5.7%, 3.2% to 10.0% (was 3.4 to 9.5); Perplexity 19.3%, 12.1% to 29.4% (was 14.7 to 24.9). Perplexity's 228 answers are worth about 78 independent ones.
- AI assistants page: each card shows the likely range; the Perplexity card says it is collected through the API, not the app. Three answers per question kept (user decision).
- Not yet done: the same correction for Google AI Overviews (its 4 searches per keyword also move together).

## 22 Nov 2026: Goal 2 delivered as a Recommendations tab

Where: https://aia-aeo-dashboard.vercel.app/recommendations (a recommendation opens with ?rec=REC-1 and so on).

How it is built
- Written analysis: docs/recommendations.py, loaded into table aeo_recommendations (title, summary, body: opportunity, evidence, winners, why, actions, change, measure, risks; plus the question keys and keyword ids behind each).
- Live evidence: the page reads the run tables for those questions and keywords, so the tables under each recommendation show the latest run, with earlier runs beside it.
- List grouped as Start here, Next, Later, Not now, Tracking fix; clicking a row opens a side panel.

Ranking rule: buyer value, then assistant (ChatGPT first: 75 of 94 AI leads), then how close we are, then effort, then stability across runs. The unit is a topic, not a single question. Changed after re-reading The Prompting Company: rank topics, let the citation mix decide own-site against outside pages, rank named-need questions above generic ones, add comparison pages.

The nine recommendations (run of 21/11/2026 unless stated)
1. REC-1 Start: "which tool for Tally" questions on ChatGPT. 0 of 30 answers recommend us on ten questions; ChatGPT cited no aiaccountant.com page on them; Docs by Ira named in 46 of 78 Tally answers; cited pages are Tally help pages, a 435-word Tally iRA tutorial (29 ChatGPT answers) and small add-on homepages. Action: one page per question.
2. REC-2 Start: ChatGPT cites our comparison pages and names other tools. Linked in 40 of 48 answers over four runs on four questions, named in 0. Its shortlist includes four tools from our own table. Action: factual verdicts on both pages, price on the GST product page, three directory listings.
3. REC-3 Next: "alternatives" questions for Docs by Ira and Vyapar TaxOne. Named in 10 of 27 answers, linked in 1; cited pages are rivals' compare pages and G2, Capterra, Slashdot alternatives pages.
4. REC-4 Next: lists quoted for "best AI accounting software in India". On 1 of the 4 most-cited lists (flickai.in yes; zoffer.in, skillopediagroup.com, appadvisor.in no). 0 of 81 answers on nine questions.
5. REC-5 Next: Google, AI tools for chartered accountants. Page one on six keywords (470 searches a month), AI Overview links to us in 0 of 24 searches.
6. REC-6 Later: six Tally searches on Google, 6,500 a month, we are not on page one.
7. REC-7 Later: Tally how-to questions, 0 of 30 ChatGPT answers name us; lower buying intent; control group for REC-1.
8. REC-8 Not now: generic invoice OCR and accounts payable questions, 0 of 72 answers; global vendors win.
9. REC-9 Tracking fix: about ten brands ChatGPT recommends (ClearTax, Masters India, KDK Spectrum, IRIS Sapphire, Winman, TallyConnects, InvoiceAI, udiMagic, Excel2Tally, Quick2Tally) are not on the competitor list.

Limits to state in the review
- Four runs over five days (two for Gemini and Perplexity).
- "Why they win" is our reading of the cited pages; the data shows who is cited and named, not why.
- Cited pages were read on 22/11/2026 by fetching them; SaaSworthy blocked the request.
- Product claims on new pages (what Docs by Ira cannot do, prices) need the product team's check.

## 22 Nov 2026: Recommendations broken into individual tasks with channel labels (user request)

- New table aeo_rec_tasks (source docs/rec_tasks.py): 38 tasks under the nine opportunities. Each task is one thing to make (a page, a video, a post, a listing), with a channel label, the tracked questions and keywords it targets, the evidence for it, the cited example to model it on, what to include, and "done when".
- Channels: Website 13, YouTube 8, Outreach 4, LinkedIn 3, Facebook 2, Directory 2, Review site 2, X 1, Reddit 1, Instagram 1, Tracking 1.
- Rule kept: a channel task exists only where the baseline shows that channel cited for those questions or keywords. Evidence found on 22/11 (run of 21/11):
  - Google AI Overviews cited a YouTube video in 238 of 369 AI Overviews (64 keywords, 123 different videos); LinkedIn in 35 (9 keywords), Reddit in 38 (10), Instagram in 25 (9), Facebook in 25 (9). None mentions AI Accountant in its title.
  - Assistants cite social far less: Perplexity cited YouTube in 27 of 270 answers (9 questions); ChatGPT cited LinkedIn in 9 answers, X profiles of vendors in 14 (9 questions), YouTube in 6.
  - So most video and social tasks are justified by Google AI Overviews, not by ChatGPT. Not every question gets every channel.
- Page: rows are tasks under each opportunity, filter chips by channel, task panel (why, what to make, model, what it should move live, done when) and opportunity panel (the reasoning, now listing its tasks). Links: ?task=T-02, ?rec=REC-1.
- Questions in REC-7 (the control group for REC-1) were kept out of REC-1 task targets.

## 22 Nov 2026: Recommendations page simplified to a flat task table (user request)

- One flat table, no groups: Task, Type, Content, Channel, Priority, Assignee. Sorted by priority (High = the two "start here" opportunities, Medium = "next", Low = "later" and tracking). Filters: channel, assignee.
- Assignee column: Unassigned, Wasif Kareem or Devansh Saini, saved from the page (aeo_rec_tasks.assignee, route /api/task-assign). The dashboard database role may update that one column only.
- Task panel cut to four short parts: Why (two points), What to make (up to four), Example to follow (one), We will know it worked when (one). The live numbers sit behind "See the data behind this"; the full reasoning for the group of tasks is one click further.
- No "estimated lift" column: we have no sound way to estimate it from four runs.
- The opportunity with no tasks (generic invoice OCR questions, left alone on purpose) no longer shows in the list; it is still at ?rec=REC-8.

## 22/11/2026: Recommendations rebuilt per question and per assistant

**Why.** Each assistant cites different sources for the same question (ChatGPT and Gemini share 6% of sites, ChatGPT and
Perplexity 8%, Gemini and Perplexity 13%). The first version grouped questions by topic and picked channels by hand.
Decision with the user: the channel must not be chosen up front; the sources each assistant cited for each question decide it.

**What changed.**
- New generator in `scripts/recs/` (export, read cited pages, build, load). It replaces the hand-written
  `docs/recommendations.py` and `docs/rec_tasks.py`, which stay in the repo as history only.
- It read 1,640 cited pages from the run of 21/11 (1,470 readable; the rest sit behind bot checks and are marked unread).
- Output: 315 tasks for 85 questions and 78 Google searches. Website 142, Outreach 80, YouTube 48, LinkedIn 13,
  Review site 11, Reddit 11, X 4, Instagram 4, Facebook 2. By priority: High 113, Medium 86, Low 116.
- New table `aeo_rec_questions` (one row per question or search, with what each assistant did and the sources it used).
  `aeo_rec_tasks` gained `assistants`, `priority`, `score`, `start_here`, `based_on_run`, `gen`. Loader function
  `aeo_recs_apply_json`. The 38 old tasks and 9 old recommendations are switched off, not deleted.
- The nine assignments made on the old tasks were carried to the new tasks on the same questions (Wasif Kareem 17 tasks,
  Devansh Saini 5).
- Page: Tasks view (Task, Type, Channel, For, Priority, Assignee) and a By question view (recommended per assistant,
  tasks, priority). Opening a question shows, per assistant, the sources it cited and the tasks that follow. Detail is
  loaded on open through `/api/rec-item`.

**Rules.** See `scripts/recs/README.md`.

**Known limits.**
- The list is rebuilt by hand after a run; the page says when a newer run exists.
- Page types come from rules (domain lists, how often a site names itself, list-style titles), so a few pages will be
  mis-typed. Unread pages are flagged in their task.
- A question and a Google search on the same subject each get their own page task; they are not merged.
- Tracked competitor names are the 11 in `aeo_competitors`; "names X" lines under-count untracked tools.

## 23/11/2026: Task panel reordered for the Goal 2 review

Asked for by the user ahead of the review meeting: the panel must explain itself under cross-questioning.

- Order is now: **Task** (one specific sentence saying what to make and where it is published, plus up to three points),
  **What's driving this recommendation** (the prompt or prompts covered with our score per assistant, what the
  assistants do today, and the competitor pages we are imitating with who cites each), **Why this should work**,
  **Check before starting** (only when the source was not cited in the previous run or could not be read), and
  **We will know it worked when**.
- The kind of page is taken from the question's wording and the kind of pages cited for it: comparison page,
  alternatives page, pricing guide, step-by-step guide or short guide on the blog, or a product page under Products.
- Outreach rules tightened: unread pages only count as lists when the title says so, and government and large vendor
  sites are excluded. Tasks went from 315 to 305 (Outreach 80 to 70).
- Loader fixed: a rebuild now switches off tasks it no longer produces (it only did so when the run changed).

## 23/11/2026: New page or update, decided against our own site and Search Console

**Why.** The first task said "new page" for "best AI tool for tally prime" although we already have
`/blog/ultimate-guide-tally-prime-automation` ("Tally Prime AI Tool"). The generator only knew about pages of ours that
an assistant had cited. The user also raised the risk that updating a page breaks the searches it already ranks for.

**Rule agreed with the user.**
1. Close page with real Google traffic (100+ clicks in 90 days), or any product, tool or landing page: add a section only.
   Keep URL, title, main heading and existing sections.
2. Close blog page with little traffic: free to rework.
3. Our nearest page is about something else: write a new page and link to it from the old one.

**How it is applied.** `scripts/recs/ours.py` reads all 445 URLs in the sitemap with their titles, plus 90 days of
Search Console clicks and the searches each page ranks for (23/08 to 20/11/2026). `build.py` scores each of our pages
against the prompt by title and by ranking searches (0.8 or more is a close match, 0.5 to 0.8 is a related page), with a
small bonus for a page an assistant already cites.

**Result for the 142 website tasks.** Add only 35, rework 49, new page linked from a related page 52, new page 6.
Each update task also says which other prompts the page is already cited for (to keep those parts), how many other tasks
touch the same page, and to watch the page's Google clicks for four weeks after the change. The panel shows "Our own
page on this" with its clicks and searches.

**Limits.** Matching is by words in titles and searches, so a few matches will be loose. The 100-click line is a starting
point. Several prompts often point at one page (ten at `/blog/best-ai-tools-for-ca-in-india`); they are separate tasks
with a note to do them in one edit, not merged.

## 23/11/2026: Website tasks now read our own pages and the full answers

**Why.** The task for "best AI accounting software for small business" told us to list AI Accountant on
`/blog/best-accounting-software-for-small-businesses-in-india`, which already lists it as number 1. The generator had
matched our pages by title and searches only, never by what is on them. The user asked for every page of the site to be
read first.

**What changed.**
- `ours.py` now reads the content of all 445 sitemap pages: headings, text, tables, last-updated date.
- `export.py` also pulls the 810 full answers of the latest run. Tools named in an answer are now found in the answer
  text (about 65 tool names), not only among the 11 tracked competitors.
- Each update task is built from the gap between our page and the cited pages: tools the assistants name that the page
  lacks, wording of the question missing from title and headings, no comparison table where the cited pages have one,
  how our name is written, length (rework only) and age. The panel shows "Missing next to the cited pages" and
  "Already on the page".
- If our page lacks nothing, no page task is made; the question view says so. 36 questions and searches are in that state.
- New evidence line per assistant: on how many of the pages it cited each named tool appears, and on how many we do.
- Where an assistant read our page, named other tools from it and skipped us, the task says so and points to the
  outreach and listing tasks as the stronger lever.

**Finding worth keeping.** On the small-business page our name is written "AIAccountant" (6 times) and "AIA" (4), never
"AI Accountant". Six pages on the site use "AIAccountant"; 398 use "AI Accountant". ChatGPT cited that page and named
Zoho Books, TallyPrime and Vyapar (numbers 2 to 4 on our list) without naming us (number 1).

**Result.** 267 tasks (was 305): Website 106 (add only 25, rework 29, new page linked from a related page 52),
Outreach 68, YouTube 48, LinkedIn 13, Review site 11, Reddit 11, X 4, Instagram 4, Facebook 2.

**Limits.** Tool names are matched by a fixed list, so a tool outside it is not seen. Why an assistant skips our name on
a page that lists us is not visible in the data; the task states the observation and the differences, not a proven cause.

## 23/11/2026: Side experiment E20261123-HIRE (the new /hire-accountant page)

Asked by the user: does the new page https://www.aiaccountant.com/hire-accountant relate to any tracked prompt? It does
not, so six "hiring an accountant" prompts were run once as a separate experiment. Nothing was added to the dashboard or
to the tracked prompt list.

- Prompts: `docs/experiments/E20261123-HIRE-prompts.json`. ChatGPT, Gemini and Perplexity, 2 answers each, India: 36 answers.
- Script: `scripts/exp_prompts.py`. Data: table `aeo_prompt_experiments` (new; the dashboard role has no access to it).
- Cost: about $0.15.
- Result: AI Accountant named in 0 of 36 answers. Our site linked in 8 of 36 (ChatGPT 4, Perplexity 4), through four older
  blog posts: best-virtual-accounting-services-india, outsourced-bookkeeping-india-complete-guide,
  ai-accountant-vs-human-accountant and accounting-automation-software. The new page is not cited (published the same day,
  not yet in the sitemap). Only 8 of 36 answers mention AI as an option at all. Gemini cited no sources on 5 of 6 prompts.
- Read: best fit for the page is the cost prompt and the outsource-or-in-house prompt. "Hire an accountant for Tally data
  entry" is answered with job boards and freelancer sites and is not worth chasing.
- Two answers per prompt and one run: treat as a first look, not a measurement.

## 23/11/2026: Prompt P089 added for /hire-accountant, with its first answers filled into the last two runs

Asked by the user, who accepted the effect on the numbers.

- New tracked prompt **P089 "how much does it cost to hire an accountant in India"** (list v4, unbranded, decision stage).
  Chosen from the six tried in experiment E20261123-HIRE because it fits the page best and none of our pages is cited for it.
- Its answers were placed in the runs of 19/11 (R20261119-M1) and 21/11 (R20261121-S1): three per assistant per run, 18 in
  all. **All 18 were collected on 23/11/2026**, two from the experiment and four more per assistant collected for this
  (about $0.10). They went through the normal apply functions, so `captured_at` shows the true date. Each run has an event
  `prompt_backfilled`, and the prompt's `change_note` says the same.
- Effect on the last two runs: unbranded answers per assistant go from 228 to 231, with no extra recommendation, so the
  headline rates dip slightly (ChatGPT 12 of 231, Gemini 13 of 231, Perplexity 44 of 231 on 21/11). The run of 25/11 is the
  first true reading for this prompt.
- Recommendations: task `W-P089` "New page for …" is first on the list, marked Done by Wasif Kareem on 23/11/2026
  (published at /hire-accountant). The panel carries a note that the prompt was added on 23/11 and when its answers were
  collected. `scripts/recs/done.json` holds finished work so a rebuild keeps it; `extra_urls.txt` in the working folder
  lets `ours.py` read a page that is not in the sitemap yet.
- Page: tasks have a Done state (shown in place of priority; filter "Done").

## 24/11/2026: Webflow agent for the website tasks (drafts only)

Asked by the user: an agent that takes the top 7 to 8 website tasks each day, writes the pages in Webflow as drafts, marks
the task Draft on the dashboard with "done by the agent", and assigns it to Wasif Kareem.

- **Instructions:** `docs/agents/webflow-agent.md`. Blog work only (new posts as Webflow drafts; updates edit the existing
  post and wait unpublished). Never publishes, deletes or unpublishes. Facts about us only from aiaccountant.com.
- **User decision:** updates edit the live post directly. If a site publish pushes them live, that is accepted; the task must
  then show Live with the date and time.
- **Statuses:** To do, Draft, Live, Done. New columns on `aeo_rec_tasks`: agent, drafted_at, live_at, webflow ids, draft_url,
  agent_note. Functions `aeo_task_set_draft` (agent) and `aeo_task_set_live` (only Draft to Live; the dashboard role may call
  it). A rebuild of the list no longer resets Draft or Live, and keeps such tasks even if it stops producing them.
- **Dashboard:** Status column (Draft, Live, Done or the priority); the panel shows who drafted it and when, and when it went
  live. A Publish button publishes that one post in Webflow; it asks for the upload password because the dashboard is public.
  The button and the on-load "has it gone live" check need `WEBFLOW_TOKEN` in the Vercel project; without it the agent's next
  run does the check.
- **Schedule:** scheduled task "AEO Webflow agent", weekdays 08:14 IST, fresh session each time. Created switched off.
  Scheduled tasks created from a session cannot carry connectors in this organisation, so it has no Webflow or Supabase
  access until the connectors are attached in the claude.ai scheduled-tasks screen.
- **Scope today:** 77 of the 106 open website tasks are blog work. Product pages and other designed pages stay manual.
- **Pilot, 24/11:** two tasks run through the instructions. W-P044 saved as a new draft post (2,434 words, slug
  `accounts-payable-automation-cost`); W-P001 saved as an unpublished edit to the live Tally Prime post (1,758 to 2,672
  words, comparison table added, all original headings and paragraphs kept). Nothing was published. Lessons folded into the
  instructions: tasks on the same page are done in one edit; the body before the edit is stored on the task
  (`agent_before`) so it can be put back; our site has no price list, so pricing briefs describe terms without a figure;
  cover images are left for the reviewer.

## 24/11/2026: Blog images (cover and in-post figures)

Asked by the user: automate the cover image (text over image, logo on top, author at the bottom) and images inside posts,
in one theme close to the brand.

- `scripts/blog-images/render.js` draws images from templates with the pre-installed browser: cover (dark or light), bar and
  range charts, cards, checklist, table and steps. No image model, so text, logo and numbers are exact. Theme follows the
  brand guide (white, black, grey, one accent `#314DD0`, the official A-Star files).
- `scripts/blog-images/upload.py` hosts them in a new public Supabase storage bucket, `blog-images`.
- Samples made for the pilot draft "accounts payable automation cost" and sent to the user for a decision on the theme.
- Placement tested on the hidden pilot draft (item `6b0566d499a121803e39d9c0`): the cover went into `main-image` and
  `thumbnail-image` as `{url, alt}`, and three `<figure>` blocks went into `post-body`. Webflow copied every image to its own
  CDN and rewrote the addresses, so posts do not depend on the Supabase bucket after saving. The post stayed an unpublished draft.
- Not yet in the daily agent's instructions: waiting for the user's decision on the theme (dark or light cover).
- **Theme approved by the user, 24/11:** dark cover only, with more character (accent glow and a faint grid on black, an
  accent edge, a rule above the author). The image step is now in `docs/agents/webflow-agent.md`: a cover for every new
  post (existing covers are never replaced) and two to four figures per post. No pilot run was made after this change, at
  the user's request; more changes are coming before the agent is used.
- The scheduled task's prompt is now a short pointer to the instructions file in the repository, so later edits to the
  file take effect without touching the task.

## 24/11/2026: Blog audit, and two standing rules for the Webflow agent

- Audit of the 224 live "Ai Accountant" blog posts, the old n8n blog workflow and the blog page template:
  `docs/blog-audit.md` (per-post notes in `docs/blog-audit-notes.md`).
- Rules from the user, now in `docs/agents/webflow-agent.md`: the agent never edits the homepage in any way; pages that do
  well on Google get no major changes. In practice: 300+ clicks in 90 days means the agent does not edit the page at all;
  100 to 299 means small additions only.
- Decision not to backfill CMS fields in bulk: the "Updated On" date shown on every post is the item's own last-updated date
  (it matches on 367 of 370 posts). Filling thumbnail or updated-date fields on all 227 posts would stamp today's date on
  every one of them when published, which would misstate freshness and touch the top pages. Fields are filled when a post
  is edited for a real reason.

## 24/11/2026: Blog template fixes in Webflow, first step (staged, not published)

Findings (read-only investigation): the Article schema is page-level head code on the Blog Posts template
(`67ed19ac5d8a1253defd24d6`) and binds the author with a path that does not resolve, so the name is empty on every post.
The Authors template (`67ed19ac5d8a1253defd24d4`) is switched off for publishing and holds a leftover design. FAQ schema is
added by a browser script, so crawlers that do not run scripts never see it. The site has no branching: staged template
changes go live with anyone's next full publish.

Applied, staged only:
- Open Graph title and description on the Blog Posts template now copy the SEO title and description. The image is not set
  (the connector can only set a fixed image, not the post's own).
- The LinkedIn icon in the author block is bound to the author's `twitter-profile-link` field, which is where LinkedIn
  addresses are stored. "Open in new tab" may have been lost in the change.

Prepared, not applied: `docs/webflow-template/head.proposed.html` (adds `dateModified`). The values before the changes are in
the same folder, so each can be put back.

Not done, and why: replacing the head code block through the connector is untested for field bindings and would affect every
blog post, so it waits for a test on the webflow.io staging address. Author pages need the template switched on in the
Designer, which the connector cannot do.

## 24/11/2026: Article schema fixed on the blog template (staged; tested on staging)

- Head code of the Blog Posts template now carries `dateModified` (the item's last-updated date) and an author object with
  the real name and `https://www.aiaccountant.com/author/<slug>`. The broken path was `author.name`; the working form is
  `author:name` and `author:slug`. Field tokens written through the connector behave as real bindings.
- Tested by publishing to the webflow.io staging address only. Three posts checked: JSON parses, every existing field equals
  the live site, new fields hold real values. The custom domains' last-published time was unchanged before and after
  (2026-11-24T11:25:49Z). The stored code is in `docs/webflow-template/head.after-schema-fix.html`.
- Until the Authors template is switched on, the author address in the schema points to a page that does not exist yet.
- The staging address is open without a password, and the staging publish carried other people's pending changes to it.

## 24/11/2026: Live publish by the site owner, and the Authors template rebuilt

- The site owner published the live site at 13:24:45 UTC. That put the staged fixes live: Article schema with author name,
  author address and `dateModified`; Open Graph title and description; working LinkedIn icons. Checked on four posts, the
  homepage and the blog index straight after: all healthy. The pilot rework of the Tally Prime post went live with it.
- Authors template (`67ed19ac5d8a1253defd24d4`) rebuilt, staged: current navigation and footer, a profile block (photo,
  name as the only H1, role, bio, LinkedIn link, all bound to the Authors collection), SEO title and description, Open Graph,
  and Person schema in the head code. The old navigation, footer and six unfiltered post lists were removed.
- Not possible through the connector, left for the Designer: the "Articles by" list filtered to the current author; hiding
  empty fields; switching the template on (`shouldPublish` is still false, which is why author addresses return not found).
- Not yet verified: how the page looks, and two token types in the Person schema (image and link). They can only be checked
  once the template is switched on and published to staging.

## 24/11/2026: FAQ schema field, and the audit's writing rules saved in the agent

- New rich-text field on Blog Posts, "FAQ schema" (`faq-schema`). The blog template renders it through a hidden rich-text
  element at the end of the body, so a post with the field filled serves a FAQPage JSON-LD in the page's own HTML, where
  crawlers that do not run scripts can read it. A plain-text field could not be used: Webflow HTML-escapes plain text in
  page code, which breaks JSON.
- One line added to the footer script so the browser-built FAQ is skipped when the served one is present. Every other byte
  of the footer is unchanged; the earlier version is in `docs/webflow-template/footer.before-faq-guard.html`.
- Tested on staging: the test post (Tally Prime) serves one valid FAQPage with its 10 questions and still has exactly one
  after scripts run; two other posts behave exactly as before. Not published to the live domains by us.
- Side finding, already the case before today: the same escaping puts `&amp;` and `&#39;` into the headline or description
  of the Article schema on 87 posts. The data stays valid; the text is slightly off.
- `docs/agents/webflow-agent.md` now holds the FAQ field format and the writing rules from the audit ("How to write a post").

## 24/11/2026: Company context for the Webflow agent, and the build brief

- `docs/agents/aiaccountant-context.md`: what AI Accountant is, features marked live or roadmap, what it does not do, who it
  is for, pricing and trial wording, numbers and customers that may be quoted (each with its source), competitors, trust
  claims, pages to link, voice, and what never to say. Compiled from the old n8n workflow's prompts, the site's llms.txt and
  the live product and case-study pages. Nothing in it is new: every line traces to one of those.
- It ends with 22 open questions where our own sources disagree (trial, guarantee length, price, customer count, accuracy,
  setup time, supported Tally versions and more). The agent is told not to state any of them until they are settled.
- Every website task now carries a build brief (`body.build`): page type, who makes it, address, SEO title, meta description,
  format, word target, tools to compare, images, schema and the full prompt. The task panel shows it; the agent reads it.

## 24/11/2026: Blog template redesign, on staging only

Targeted redesign of the Blog Posts template (`67ed19ac5d8a1253defd24d6`), staged in Webflow and published to the webflow.io
staging address only. The custom domains' last-published time is unchanged (2026-11-24T13:24:45Z).

- Byline under the title: author photo, "By" and the name, the updated date and a reading time worked out from the post's
  length (the old "3 min read" was fixed text).
- Tables fit the column (16px cells) or scroll; before, the fourth column was clipped.
- Phone: title at 32px, tidy date line, cover image kept inside the screen. Smaller gap between header and body.
- New styles for what new posts carry: a quick-answer callout (`blockquote`), figures and captions, and a small source line
  (paragraphs of emphasised text starting "Source").
- Everything is one `<style data-blog-redesign>` block in the head code, one `<script data-blog-redesign>` in the footer
  code and one new byline element. No existing element or class was edited. How to undo it:
  `docs/webflow-template/redesign/REVERT.md`, with before and after code beside it.
- Not possible through the connector: making the author name a link (tokens do not render inside embed code, and a link
  cannot be bound to the author reference). One step in the Designer, or a script fallback.
- Effect on old posts to review: 393 quote blocks in 199 posts become tinted boxes; table cell text is smaller; small
  centred figures are centred.

## 24/11/2026: Two blog designs from one template, chosen per post

Decision by the user: existing posts keep the current design; new posts get a new one in the style of the new cover images.

- New Switch field on Blog Posts, "New design" (`new-design`), unset on every existing post.
- The new look lives in one embed element on the template (`08fc191d-2a6c-72d6-93c1-6bf862f92b29`) that Webflow outputs only
  when the switch is on, together with the byline element. The earlier all-posts redesign was taken out again: head and
  footer code are back to what they were before it.
- New look: black header band with the blue glow and faint grid, bold white title, byline with reading time, cover image
  not repeated on the page; white body in a 744px column, Inter at 18px; quick-answer box, black-header tables that fit or
  scroll, figures with captions, grey source lines; sidebar and author box with thin borders.
- Checked on staging: four old posts match the live site (no style or layout difference on any element; the only HTML
  differences are the hidden FAQ element and the FAQ guard line staged earlier). The accounts payable automation cost post
  (`6b0566d499a121803e39d9c0`) has the switch on and shows the new look on staging.
- Not published to the custom domains by us (last published 2026-11-24T13:24:45Z, the owner's publish).
- How to undo, and how to switch a post: `docs/webflow-template/new-design/REVERT-v2.md`.
- The Webflow agent sets the switch on for posts it creates, and never changes it on an existing post.
- Also fixed: the dashboard decided "Live" from Webflow's item publish time, which a staging publish also moves. It now reads
  the live page (address answers for a new post; "date modified" on or after the draft day for an edited one).

## 25/11/2026: WhatsApp banner and exit popup switched off on blog pages

Request by the user: remove the WhatsApp bot top banner and the exit popup from blog pages.

- Both come from one block of site-wide footer code, each with its own list of excluded paths. `/blog` was added to both
  lists (`excludedPrefix`), which covers the blog index and every post. Nothing else in the block changed.
- Checked on staging: the footer code on the homepage, blog index and a post is identical to the old code apart from those
  two lines; the homepage still shows the banner and popup; blog index and posts show neither, desktop and mobile.
- Published to staging only. Goes live with the next site publish.
- Left as is: on phones the banner's style sheet keeps 62px of empty space at the bottom of every page without the banner
  (already the case on the demo pages).
- Code before the change: `docs/webflow-template/site-footer.before-blog-exclusion.html`.
- A fact sheet for team review (facts blogs state, 16 open questions with pricing first) was written as a Claude doc from
  `docs/agents/aiaccountant-context.md`.

## 25/11/2026: WhatsApp banner back on blog pages, slimmer

Change of mind by the user: bring the top banner back on blog pages, shorter than before. The exit popup stays off there.

- `/blog` removed from the banner's excluded list; it stays in the exit popup's list.
- On blog pages the banner gets the class `wa-slim`: 34px high on desktop instead of 54px (smaller padding, text and button).
  Other pages keep 54px. The phone version (bar at the bottom, 50px) is unchanged.
- Checked on staging; published to staging only.

## 25/11/2026: Navbar and dark header moved up under the slim banner

Request by the user: no gap between the banner and the navbar; the blog header image touches the banner; navbar sits over it.

- Cause: the navbar has a fixed 55px offset in the site style (made for the 54px banner), and the new-design header left
  76px of white space above itself for the navbar.
- Fix, in the blog post template head code only (`<style data-blog-top>`): navbar offset 34px when the slim banner is
  present (desktop); on new-design posts the dark header starts directly under the banner with the navbar over it.
- Old-design posts: only the navbar moves up. Blog index page not changed (its navbar still has the 21px gap).
- Checked on staging, desktop and phone. Published to staging only.

## 25/11/2026: Slim WhatsApp banner on every page

Request by the user: make the banner height change site-wide (this includes the homepage, at the user's request).

- Site footer code: the banner always gets the `wa-slim` class (34px on desktop instead of 54px), and the navbar offset is
  34px wherever the slim banner shows (desktop). Phone bar at the bottom unchanged. Exit popup still off on `/blog` only.
- Checked on staging: homepage, blog index, two product pages, about, customer stories, hire-accountant: banner 34px,
  navbar directly under it. Footer code matches the intended text exactly.
- Published to staging only.

## 25/11/2026: India-only rule, post rewrite, author link

- Webflow agent rule 13 "India only": prices in ₹ only and only from Indian sources, comparisons led by tools sold in India
  (one or two global tools allowed per post, marked as dollar-priced, by the user's decision), Indian rules and examples.
- `/blog/accounts-payable-automation-cost` rewritten under that rule (no dollar figures, ten Indian tools with sourced ₹
  prices, three new figures, FAQ schema filled). Before-state: `docs/webflow-template/ap-cost-post.before-india-rewrite.json`.
- The site was published live by the owner at 2026-11-25T07:00:41Z: slim banner, new design switch, FAQ field and author
  pages (`/author/<slug>`) are now live. The post rewrite and the author link were staged after that publish.
- Author name in blog posts now links to the author page: a small script in the blog template head code wraps the name in
  the byline (new design) and in the "Written By" box (all posts). Checked on staging for three posts and two authors.

## 25/11/2026: Outreach contacts on every outreach task

- New column `aeo_rec_tasks.contact` (kept apart from `body`, so regenerating tasks does not wipe it) and an "Outreach contact"
  section in the task sidebar: status, name, role, email, confidence, where found, other addresses, LinkedIn, form, date.
- Method, in order: the cited page and the site's contact, about, author, policy and submit pages (free); Apollo for named
  people (7 credits, 7 emails); Hunter domain lookup through treg for sites with nothing (17 lookups).
- Result for 68 tasks: 55 with an email, 5 with a contact form only, 8 not found (incbusiness.in x4, totumai.in, agentcfo.org,
  5minsystems.com, mileseducation.com).
- By the user's decision the section shows the full contact details on the public dashboard.
- Scripts: `scripts/outreach/`.

## 25/11/2026: Recommendations rebuilt from run R20261125-S1, and made automatic

- Cause of the delay: the rebuild only ever ran by hand, and `export.py` / `urls.py` had the run ids written in. Both now
  take the last five finished runs from `aeo_runs`. `load.py` refuses to save fewer than 20 tasks (a first attempt built
  an empty list from stale run ids and overwrote the "By prompt" rows for a few minutes; tasks were not affected).
- Rebuilt list: 260 tasks (120 High, 56 Medium, 84 Low; 73 outreach, 57 update page, 50 new page, 44 video, 21 post,
  9 listing, 6 thread answer). 68 old tasks switched off. Draft, Live and Done statuses, assignees and contacts kept.
- 36 new outreach tasks: 7 reuse a known contact for the same site, 17 found on the site, 7 form only, 5 not found.
- Scheduled task "AEO recommendations refresh", daily 07:53 IST: rebuilds when a newer finished run exists, then looks up
  contacts for new outreach tasks from free sources. Instructions: `docs/agents/recs-refresh.md`.

## 26/11/2026: LinkedIn profiles on outreach tasks (LinkedIn outreach comes before email)

Decision by the user: do LinkedIn outreach first, email second.

- Each outreach task's contact now carries `linkedin_url`, `linkedin_name`, `linkedin_role`, `linkedin_confidence`,
  `linkedin_company` and `linkedin_status`. The "Outreach contact" section lists LinkedIn first, email after.
- Method: profile links on the site itself, Apollo results, then Google searches through treg (about 190 searches, $0.35),
  each match checked by hand against the name and the site. No profile was saved on a name match alone.
- Result for 73 tasks: 39 with a person's profile (14 confirmed by name and site, 11 linked from the site itself, 10 a
  founder or senior person rather than the page author, 4 likely), 11 with a company page only, 23 with nothing.
- Search script: `scripts/outreach/linkedin_find.py` (matching is manual).
- Second and third rounds (company-name searches, names from an Apollo domain search): 44 of 73 tasks now have a profile.
  Apollo enrichment could not be used: the team's credits ran out (they reset on 13/12/2026). 29 tasks across 25 sites have
  no profile that can be tied to the site; each carries a note saying so.
- Round four, through treg: Apollo enrichment on treg's key ($0.026 each) for four people Apollo lists, and treg's routed
  people search on 22 sites ($0.49 in total). Added dclouds.in (Biplob Dev, founder), geekchamp.com (Yordan Pavlov, CTO),
  nytech.in (Naveen Raj, marketing) and agentcfo.org (likely). The routed search mostly returned look-alike companies
  (Curation Suite for curatesuite.com, Descript for descriptra.com), which were rejected. 49 of 73 now have a profile.

## 26/11/2026: Outreach note on every outreach contact

- By the user's decision, any of author, owner, founder, marketing person or editor counts as a valid LinkedIn contact.
- Each contact now has `relationship` (author, owner or founder, marketing or content, editor, site's own profile) and
  `outreach_note`: who the person is to the page, what to ask, the page and the tools it lists, which assistants cite it,
  whether one message should cover several pages, the audience angle, and a warning where the match is only likely.
  Shown at the top of the "Outreach contact" section. Generator: `scripts/outreach/outreach_notes.py`.
- Round five on the 24 tasks (21 sites) with no profile, by the routes the user suggested: company LinkedIn page then its
  founder or marketing lead (no company page exists for 15 sites; the 4 that have one list no employees), employee lookup
  by domain (none), and person-behind-the-email through Apollo on treg (none; only the company name for two). No new
  profiles. Each task's note now lists what was tried. Cost about $0.10.

## 26/11/2026: LinkedIn outreach: plan, drafts and agent instructions (not switched on)

- Tool chosen by the user: PhantomBuster (Auto Connect, Message Sender, Inbox Scraper), driven by a Claude agent through
  PhantomBuster's connector. Flow chosen by the user: connection request with no note, personal message after acceptance
  (avoids the LinkedIn Premium need: free accounts get 3 personalised notes a month per LinkedIn's help page).
- Known risk, stated to the user: LinkedIn's terms do not permit third-party automation; accounts can be restricted.
- Drafted for 41 people covering 49 tasks: `li_message` and `li_followup` on each contact, shown in the "Outreach contact"
  section. One message per person even when they cover several pages. Generator: `scripts/outreach/linkedin_messages.py`.
- Agent instructions: `docs/agents/outreach-agent.md`. Waiting on: paid PhantomBuster plan, the sending account, the
  PhantomBuster connector on claude.ai, a shared Google Sheet.

## 26/11/2026: Outreach sites classified by kind

- Each outreach contact now has `site_type` and `site_type_note` (shown as "Kind of site"): directory or affiliate list
  site, publisher or media, software or product company blog, agency or personal brand, training provider, open platform.
  Classified by hand from the page titles, site signals (advertise, submit and write-for-us pages) and who runs the site;
  not every site was re-read, so treat a few as provisional.
- Three flagged: trulyinvoice.com (direct competitor), finifi.io (overlapping product), credfloat.in (its own product page).

## 27/11/2026: "What the agent did" as bullets

- By the user's request the agent's note on a task is now a short bullet list of the exact changes (Added, Changed, Removed,
  Left for a person) or, for a new page, a few bullets on what it is, what was left out and what is left for a person.
- Dashboard: notes written with "- " bullets render as labelled lists; older paragraph notes still render as text.
- `docs/agents/webflow-agent.md` now gives the note format with examples. The 34 existing notes were rewritten to it.

## 27/11/2026: Publish button no longer asks for a password

Explicit decision by the user, after being told the risk. Anyone with the dashboard link can now publish a Draft task's
page to the live site. The button asks "Publish this page on the live site now?" to prevent a mis-click, and the route
still only publishes a task that is in Draft with a recorded Webflow item. The Search Console upload keeps its password.

## 27/11/2026: Quick answer is a normal heading, not a box

- Feedback from the user: the quick answer looked different from the rest of the post. Cause: on five posts it was a
  custom-code box with its own styles (`qa2-box`).
- Agent rule changed: `<h2>Quick answer</h2>` plus plain paragraphs, never a box, embed or bold run-in label.
- Fixed (staged in Webflow, not published): accounting-automation-software, manufacturing-accounting-software,
  reconcile-tally-gst-reports-ai, best-ocr-for-handwritten-invoices, best-software-for-invoice-data-entry. Wording kept;
  everything else in each body verified identical. 9 other agent posts were already in heading form; 3 have no quick answer.
- Before and after bodies: `docs/webflow-template/quick-answer-fix/`.
- Later the same day, by the user's choice: the quick answer is shown in a box again, but drawn by the page template, not by
  code inside the post. The post body stays a normal heading plus paragraphs; a style and a few lines of script in the blog
  template head wrap the "Quick answer" heading and up to two paragraphs after it in a light box with a blue left edge.
  The heading keeps the same size as the post's other headings. Checked on staging, desktop and phone; staging only.

## 27/11/2026: New posts only under Rohan Sinha or Harsh Khatri

Decision by the user. Agent rule added. `/blog/best-ocr-for-handwritten-invoices` was the only agent-created post under
another author (Hanumesh N): author changed to Rohan Sinha, cover re-made with his name and photo, and that one item
published live. Nothing else was staged on it. Older posts keep their authors. Before values: `docs/webflow-template/author-fix/`.

## 27/11/2026: Author page redesigned (staging)

- Request by the user: a more interesting author page in the AI Accountant theme.
- Built in the Authors template head code only: black hero band with the blue glow and grid (photo, "Author" chip, name,
  role, LinkedIn button), an About section, "Articles by this author" as a card grid with a count and Show more, and a
  closing strip to the blog. Navigation, footer and Person schema unchanged.
- The article grid reads one file per author from the public storage bucket (`blog-images/authors/<slug>.json`), because a
  list filtered by author cannot be built through the connector. 369 published posts: Rohan Sinha 169, Harshit Jain 96,
  Harsh Khatri 52, Hanumesh N 50. Refresh: `scripts/authors/README.md`; the Webflow agent does it after creating a post.
- Staging only. Goes live with the next site publish. Revert: `docs/webflow-template/author-page/REVERT.md`.

## 27/11/2026: Blog index restyled (staging)

- Request by the user: cards on /blog in the style of the author-page cards, and a better-looking page overall.
- Blog index page (`67ed19ac5d8a1253defd24d9`) head code only: black hero band with the existing title and intro, search as
  a pill, cards in the author-page style (cover, date as the blue label, title, author and "Read article"), 3 / 2 / 1 grid,
  pill pagination. No text, heading, link or post order changed; verified identical to live.
- The cards show no category, summary or reading time because the page's list does not carry those fields; adding them
  needs the Designer. Staging only. Revert: `docs/webflow-template/blog-index/REVERT.md`.

## 27/11/2026: Company context updated from the rewritten llms.txt

- The owner updated https://www.aiaccountant.com/llms.txt ("Last updated: November 2026"). It is now the deciding source
  where older site pages disagree. Snapshot: `docs/agents/llms-snapshot-2026-11-27.txt`.
- Settled and written into `docs/agents/aiaccountant-context.md`: free trial (yes), pricing model (per workspace, scales with
  company size; still no rupee figure), 500+ paying customers, about 95% accuracy on handwritten and scanned bills, up to 100
  bills at a time, up to 75% of routine tasks removed, setup in about 15 minutes, TallyPrime cloud-hosted or offline, Tally
  only (no Zoho Books or QuickBooks integration), Karbon Business (YC-backed) as parent and Korefi as a separate product,
  ISO 27001:2022 and SOC 2 Type II certified, alternatives named (Docs by Ira, Vyapar TaxOne, VoucherIT), GST scope
  (GSTR-2B and purchase register), dashboards built from Tally data, the retailer case study unnamed.
- Still open (6): guarantee, day-one automation percentages, Overview tab, Tally ERP 9, WhatsApp assistant users and name,
  bill languages. Webflow agent wording on price and trial aligned.

### 27 Nov 2026: LinkedIn outreach sequence locked
- The user supplied and locked a new two-message sequence (first message offering a link from one of our articles, DR 53, and "500+ businesses"; one soft follow-up). It replaces the earlier locked pair; payment is no longer offered.
- Applied to all 49 outreach tasks with a LinkedIn profile (41 people). Wording is in `docs/agents/outreach-agent.md`; `scripts/outreach/linkedin_messages.py` fills name and article title. `[sender]` stays open until the sending account is chosen.
- Agent still not switched on: waiting for the PhantomBuster plan, the sending account and connector access.
- PhantomBuster connector reachable; Start plan active. Sender chosen by the user: Shyam. Configured the LinkedIn Outreach Phantom (agent 8719648108517312) with 34 people, 10 requests a day, locked messages; not launched. 7 people left out (5 "Likely" matches, finifi.io, credfloat.in).
- Sender changed by the user to Wasif Kareem (identity 6133597674009155); Phantom and task messages updated. Still not launched.
- 27 Nov 2026, user go-ahead: outreach is live. Phantom set to run every weekday hour 10:18 to 18:18 IST, 10 requests a day, first message on acceptance, one follow-up after 5 days. First run read the 34 leads cleanly.
- Dashboard: each outreach task shows "LinkedIn outreach progress" (steps with dates, reply text). A task whose person replied is pinned to the top of Recommendations and flagged Important. Progress is written by `scripts/outreach/set_stage.py`, called by the outreach agent (scheduled twice a day).
- Recommendations rebuild no longer switches off an outreach task once its LinkedIn outreach is under way (migration recs_keep_outreach_in_progress).
- 27 Nov 2026 evening: first 10 connection requests sent from Wasif's account (two batches of five, launched by hand at the user's request); recorded on the tasks.
- 30 Nov 2026: audit of 'best AI tool for tally prime' (0/3 to 2/3 on ChatGPT). Measurement correct. The By-prompt panel was hiding task W-P001 (Live 24 Nov) because a rebuild no longer produced it; the panel now also lists live tasks made for the question.
- 30 Nov 2026: Google results per task page. New column aeo_rec_tasks.results, filled daily by scripts/recs/page_results.py (step 0 of the recommendations refresh). Shown in the task panel and in a new Overview card; ordinary Google searches, kept apart from the tracked AI Overview keywords.
- 30 Nov 2026: audit of won and lost prompts (25 Nov to 29 Nov runs). 25 wins: 16 have a Live task on the prompt; the other 9 were won through pages changed for other prompts (7) or with no change of ours (2). No task was missing by mistake, but the task list itself was stale: the scheduled refresh of 30 Nov stopped because the treg command is not in its environment. Rebuilt by hand on R20261129-S1 (233 tasks). Scripts now also work through a network secret for treg.to (header X-Treg-Token); the user has to add it in the environment settings.
- 30 Nov 2026: user asked to publish all nine Webflow agent drafts; published through the dashboard's publish route (7 new posts, 1 updated post).
- 1 Dec 2026: Ashish (outrightcrm.com) had replied on 30 Nov; missed because PhantomBuster's reply check and the inbox file only see a thread's last message, which was Wasif's answer. Task set to Replied by hand. Outreach agent now reads the inbox file and treats an off-template last message from us as a reply.
- 1 Dec 2026: user rule: anyone who replies gets no automatic follow-up and is handled by hand. Repliers are left out of the lead sheet; the agent checks the Phantom's message queue each run; a one-off check is scheduled for 7 Dec 10:28 IST, when Ashish's follow-up would fall due.
- 1 Dec 2026: first LinkedIn message, first line changed by the user: the page is named by its address path and the site by name, as plain text. Applied to the 31 people not yet messaged (tasks, lead sheet, and confirmed in PhantomBuster's list); the three already messaged keep what they received.
- 1 Dec 2026: 29 customer questions from demo calls added to the tracked prompt list (v4, keys D001 to D029, unbranded), at the user's request; the thirtieth duplicated C001. First collected in the 3 Dec run. Ranking: they are High priority whenever there is a gap and sit right after the Start here prompts (scripts/recs/build.py). Side experiment on ChatGPT the same day: 3 of 90 answers recommended us.
- 1 Dec 2026: HubSpot refresh automated. n8n workflow "AEO Baseline v1 | HubSpot leads from AI assistants (daily)" (id 3nF9hPK6oCVH916L, 07:25 daily, credential "Ket HS-Neon") pulls contacts with original source AI_REFERRALS or an assistant in utm_source, plus their deals, IDs only, and loads them through the new function aeo_hubspot_refresh_json (refuses fewer than 50 contacts; rebuilds aeo_hubspot_ai_deals_monthly; the hand-loaded deals are kept in aeo_hubspot_ai_deals_monthly_loaded_20261118). First run: 113 contacts received, 97 AI leads (was 94), latest lead 24 Nov, 82 deals (was 75; 5 of the 7 extra sit in earlier months, so the deal count is partly a method difference from the hand pull).
- 1 Dec 2026: user asked to publish the eight Webflow agent drafts of 1 Dec; published through the dashboard's publish route (6 new posts, 2 updated posts).
- 1 Dec 2026: manual run R20261201-M1 (with the 29 customer questions) complete; brand check saved (174 reviewed, 4 not ours); recommendations rebuilt on it: 268 tasks, the 29 questions at positions 11 to 39 right after Start here, all High, 35 tasks (29 new pages, 3 videos, 2 posts, 1 listing). On the 29: ChatGPT 0 of 87 answers recommend us, Gemini 5, Perplexity 9.
- 1 Dec 2026: Recommendations page shows prompts only (Tasks tab removed). Tasks open inside the prompt's panel with a Back to the prompt button; closing a task returns to the prompt at the same scroll position. Prompt rows show tasks acted on, drafts to review and a pinned 'Important: replied' flag; new Work filter.
- 1 Dec 2026: search bar hidden on /blog (blog index page head code), at the user's request; published to the live domains after checking on staging. An unused registered script 'blog_index_hide_search' was created on the way and is not applied anywhere.
- 1 Dec 2026: removed the 'CAlculators - The Tax People' paragraph from /blog/how-to-automate-work-in-a-ca-firm at the user's request and republished the item.
- 1 Dec 2026: acceptances were only being detected twice a day (PhantomBuster's Connections Export at 11:03 and 23:03 IST), so afternoon acceptances got no message until next morning. Now six times a day (09:33 to 17:33 every two hours, and 21:33). Six acceptances of 1 Dec picked up by hand; five first messages sent, one (skillopediagroup.com) refused by LinkedIn: no Send button.
- 2 Dec 2026: six outreach tasks had been switched off by the 1 Dec rebuild while their people were still at 'Message drafted', then contacted; one had a reply. Reactivated. Rebuilds now keep every task with a LinkedIn message drafted (migration recs_keep_all_queued_outreach), and set_stage.py reactivates a task whenever it records contact. Two new replies recorded (thefuturismtoday.com, startupadvisory.in).

### 2 Dec 2026: rankite.com outreach paused
- Owner's instruction: "pause all outreach for rankite related tasks, I'll handle them". Shihab Mia (rankite.com) replied with a paid-placement price list; the owner handles the four rankite.com tasks by hand (O-6671ef8d, O-d0b286b9, O-285fa282, O-ba794452).
- `scripts/outreach/phantom_leads.py` now skips rankite.com; the lead sheet was rebuilt without it. The outreach agent sends nothing and follows up nothing for rankite.com.
- Also recorded today: Kapil Pathak (finodeal.com) agreed to list us for free; Utsav Shukla (thefuturismtoday.com) offers a paid #1 spot only.

### 3 Dec 2026: scheduled run skips after a recent run; run of 3 Dec stalled on treg balance
- Owner approved: `aeo_ensure_scheduled_run` now creates no scheduled run when any non-test run was started in the previous 3 days (migration `aeo_scheduled_run_skip_if_recent`). Reason: the manual run of 1 Dec was followed by the scheduled run of 3 Dec only 2 days later. Next scheduled run: 7 Dec.
- Run R20261203-S1 stalled with Gemini 193 of 360: treg balance reached $0.0004 (HTTP 402). Owner topped up $10 on 3 Dec; n8n retries the 167 pending answers by itself.

## 3 Dec 2026: `/case-study` link removed from blogs

- The owner reviewed the list of our-site links the Webflow agent uses and asked for `/case-study` (CAlculators – The Tax People) to be removed.
- Live posts changed and published: `how-can-ca-use-ai-in-practice` (the CAlculators paragraph at the end of Step 1 removed) and `best-tally-automation-tools-for-cas` (the CAlculators sentence in "Proof from customers" removed). Both checked live: no `/case-study` link, no CAlculators mention.
- `docs/agents/aiaccountant-context.md`: the CAlculators row is gone from the customer table and a rule now says never to link to `/case-study`.

## 3 Dec 2026: website tasks publish automatically

- Owner's decision: website tasks no longer wait as drafts for review. The Webflow agent now publishes each post it creates or edits in the same run (item publish by id, never a site publish), checks the live address, and marks the task Live. `docs/agents/webflow-agent.md` ("Publishing", hard limits), the brief text in `scripts/recs/build.py` and the scheduled task's standing limits were changed to match.
- Backlog: 16 drafts were waiting. Owner asked for 7 today, not all at once. Published today (the ones with no `/llms.txt` or trulyinvoice.com link, which the owner has not yet ruled on): W-D017, W-D008, W-D011, W-D018, W-D012, W-D014, W-D005. All answer on the live site; tasks marked Live; author feeds refreshed.
- The other 9 (W-D003, D004, D010, D016, D009, D006, D001, D026, D013) go out through the agent's new Step 0b: up to 7 of the oldest waiting drafts per run.

## 3 Dec 2026: no links to /llms.txt

- Owner's instruction: blog posts must not link to `/llms.txt`. Rule added to `docs/agents/webflow-agent.md` (the agent still reads the file for facts; source links go to the product, help or case-study page). The 22 existing links in 17 posts, and those in waiting drafts, are still to be replaced.

## 3 Dec 2026: link clean-up in the agent's posts

Owner agreed to four changes; applied to the posts the Webflow agent created or edited (42 of 48 needed a change, 8 of them still drafts). Script kept at `scripts/links/fix_links_2026-12-03.py`.
- `/llms.txt`: all 22 links gone. Sources lines now link the home page; "up to 100 bills" and "95% accuracy" link the vendor bill matching page; "Virtual Accounting" links `/accounting-bookkeeping-services`; two in-text mentions were unlinked.
- trulyinvoice.com: all 9 links removed; the text stays as an unlinked source.
- `/book-a-demo`: 4 links now point to `/free-trial`. (16 more exist in older posts the agent never touched; left alone.)
- Other vendors' sites: each source page linked once per post, in the sources line where there is one, with `rel="nofollow"`. 162 links kept, 83 removed. Tally, government and ICAI links untouched.
- The same rules are now item 15 of "How to write a post" in `docs/agents/webflow-agent.md`.

### 3 Dec 2026: Google AI answer clicks on the dashboard

- **What:** Loaded the Search Console Generative AI report export (2 Jun to 1 Dec 2026, daily and per page, now with clicks) into `aeo_gsc_ai_daily`. The dashboard now shows visits from Google's AI answers (AI Overviews and AI Mode) in three places: Overview ("What it brought": a sentence, a monthly chart and a table column), Google AI Overviews (28-day visits tile, weekly visits chart, pages table with visits and visits per 100 appearances) and Visits & leads (one line for scale).
- **Why:** Google started reporting these clicks; they are about 13 times the visits from all AI assistants, and the dashboard only counted the assistants.
- **Limits:** The report is not available through the Search Console API, so it is uploaded by hand on Runs & raw data. These visitors are recorded as ordinary Google search in Google Analytics and HubSpot, so their leads are not counted; the 50 to 100 deals estimate is not on the dashboard.

### 3 Dec 2026: Google's AI answers now drive task priority

- **Why:** The Generative AI report shows Google's AI answers send about ten times the visits of all AI assistants together, but no Google task could be High and "Start here" was ChatGPT-only.
- **What changed in `scripts/recs/build.py`:**
  - A buyer keyword where we rank in the top 10 and the AI Overview does not link to us is High (was Medium). Other keyword gaps stay Low.
  - "Start here" is six assistant questions plus the four most-searched High Google keywords.
  - A YouTube task for a Google keyword is at least Medium.
  - A fixed task, W-GAI-001, for the small-business accounting software post (359,062 appearances, 253 visits). It is for a person, assigned to Wasif Kareem; the Webflow agent does not edit that page.
- **Result:** recommendations rebuilt on run R20261203-S1: 256 tasks; open High tasks that involve Google went from 2 to 32.

### 4 Dec 2026: title and opening rewrite on two pages (owner-approved, with a revert rule)

- **Why:** both pages are seen far more than they are clicked. Owner asked for the change only if current impressions are not put at risk.
- **Safeguards:** address, canonical and slug unchanged; the main search words stay at the start of each title; no body text removed on the accounting-software post (two intro paragraphs moved below the table, one filler line dropped); only these two items published, by item id. Before-values of all fields are in `docs/backups/2026-12-04-title-rewrite-before.json`.
- **`/blog/best-accounting-software-for-small-businesses-in-india`** (Webflow item `693babd58ecc7fdea363e5a8`):
  - Title: "15 Best Accounting Software for SMEs to Avoid GST Penalties (2026)" -> "16 Best Accounting Software for Small Business in India (2026)". The list always had 16 tools.
  - Description now names small businesses and SMEs, GST and automation.
  - New "Quick answer" paragraph first; table gained a "Best for" column; "AIAccountant (AIA)" -> "AI Accountant"; table link `/book-a-demo` -> `/free-trial`; closing line links `/free-trial`.
  - Baseline, 4 Nov to 1 Dec: 66,330 impressions, 206 clicks, position 9.8.
- **`/blog/voucherit`** (item `6a35338c1f7a08ca829a71e1`): title and description only.
  - Title: "VouchrIt vs AI Accountant: Which Tally Automation Tool Is Right for Your Business?" -> "VouchrIt (Voucherit) vs AI Accountant: Features, Pricing and Tally Fit". Most searches use the spelling "voucherit" (12,147 impressions in three months, position 3.1).
  - Baseline, 4 Nov to 1 Dec: 4,743 impressions, 22 clicks, position 4.9.
- **Revert rule:** checks on 18 Dec and 1 Jan. If a page's 14-day impressions are more than 20% below the 14 days before the change and its position is worse by more than 1.5, restore that page from the backup and publish that item.
- **`/blog/suvit-alternative`: no title change.** The Webflow agent already retitled it on 3 Dec ("Best Suvit and Vyapar TaxOne Alternatives (2026) Compared"). The real problem is that the page has had zero Google impressions since 28 July (it fell from about 2,800 a day to 0 in one day) while Search Console still reports it as indexed. That pattern fits a removal request (Search Console Removals tool, or a legal complaint), which is not visible through the API. Owner to check Search Console > Removals and Manual actions.

### 4 Dec 2026: assistant questions are now also searched on Google

- **Owner's instruction:** track the transcript-based questions in Google's AI answers too, since Google AI answers and ChatGPT are the two main channels.
- **What:** the 106 active unbranded questions of prompt list v4 were added to keyword list v2 as a new segment, `question` (keyword ids `Q-<prompt key>`, exact question text). The segment check on `aeo_keywords` now allows `question`. Competitor and own-brand questions were left out.
- **Kept comparable:** the Google headline rate, the run-by-run chart, the change verdict and the recommendations all read the `buyer` segment only, so they are unchanged. The Google AI Overviews page has a new section for the questions.
- **Not kept apart:** "Who Google links to instead" and "Most-cited websites" count every search in the run, so from the next run they include the question searches.
- **Cost:** 106 x 4 searches x $0.0028 = about $1.19 more per run. A run goes from about $4.73 to about $5.92 (ChatGPT $0.72, Gemini $0.86, Perplexity $2.11, Google $2.23). At two runs a week that is about $51 a month, up from about $41.
- **First run with them:** 7 Dec 2026.
- **Corrected the same day:** the owner meant only the questions taken from sales-call transcripts (the 29 D-series questions added on 1 Dec), not all 106. The other 77 question rows are switched off (`is_active = false`), before any run used them. Added cost is 29 x 4 x $0.0028 = about $0.32, so a run is about $5.05, about $44 a month at two runs a week.

### 4 Dec 2026: Perplexity asked once per question

- **Owner's instruction:** Perplexity's answers barely change between repeats, so ask each question once, not three times.
- **What:** `aeo_engines.samples` for perplexity set from 3 to 1. ChatGPT and Gemini stay at 3; Google stays at 4 searches.
- **Cost:** Perplexity goes from about $2.11 to about $0.70 a run. A run is now about $3.64 (ChatGPT $0.72, Gemini $0.86, Perplexity $0.70, Google $1.36), about $32 a month at two runs a week.
- **Effect on the numbers:** Perplexity's rate is now based on 120 answers a run, not 360, so its likely range is wider. First run: 7 Dec 2026.

## 4 Dec 2026: "Raise ranking" tasks for Google keywords

- Problem: some Google keywords with a gap showed "No recommendation was produced". Cause: our page already had everything the cited pages have, so the builder had nothing to add.
- Change: `scripts/recs/build.py` now makes one Website task of kind "Raise ranking" per such page (key `W-RANK-…`). It lists up to 5 of our own blog pages (related topic, with Google visits, not already linking) to link from. `scripts/recs/ours.py` now records each page's internal links for this.
- Basis: over the runs of 17 Nov to 3 Dec, Google's AI Overview linked to us in 67% of searches at rank 1 to 3, 47% at rank 4 to 10, 9% when unranked.
- Result: 26 tasks covering 39 keywords (11 High, 4 Medium, 11 Low). These are for a person; the Webflow agent skips them (`ours.mode = 'rank'`).
- Panel text: keywords Google already links to in at least half the searches now say "Google already links to us here in most searches. Nothing to do."

## 4 Dec 2026: YouTube counted as a whole on Google keywords

- Problem: a YouTube task was made only when one single video was cited in at least half of a keyword's searches. Google often rotates between videos, so keywords with YouTube in most searches got no task.
- Change (`scripts/recs/build.py`, `cell()`): on Google, if no YouTube video passes the per-video rule, the two most-cited YouTube videos for the keyword are still counted as sources.
- Result: YouTube tasks went from 37 to 47. No other task type changed.

## 4 Dec 2026: the Webflow agent now does the "Raise ranking" link tasks

- Owner's decision: the agent adds the internal links itself, including from posts with 300 or more Google clicks.
- Rules (`docs/agents/webflow-agent.md`, Step 2b): one link per source post per task, inside existing body text or one added sentence of at most 25 words; nothing else in the post changes; at most 3 new links per source post per run; skip where the topic does not fit or the link already exists; published by item id.
- Not used as sources until January 2027: `/blog/best-accounting-software-for-small-businesses-in-india`, `/blog/voucherit` (title-rewrite measurement) and `/blog/suvit-alternative` (under investigation).
- Undo record: each task stores the paragraph before and after for every source post changed (`agent_before`).
- Size: 26 tasks, up to 130 links from 68 source posts. First run 4 Dec: the 11 High tasks. Rest follow in later runs, 10 tasks a run.

## 4 Dec 2026: internal-link runs, result

- Two agent runs. 25 of 26 "Raise ranking" tasks are Live: 102 links added, 23 skipped (topic did not fit, post already had 3 new links in the run, excluded post, or only the FAQ mentioned the topic).
- Left To do: W-RANK-c4205d67 ("ai bookkeeping"). Its target is `/products/bookkeeping-automation`, a product page; the agent's step covers blog targets only.
- The 3-links-per-post cap was per run, so across both runs `/blog/tally-integration-with-ai-accountant` received 6 new links and `/blog/reconcile-tally-gst-reports-ai` 5.
- Weak fits to review: unit-economics-calculator-india ("Tally integration software"), payroll-in-tally-prime-setup ("bank statement to Tally"), hsn-code-list ("handwritten invoice OCR"), all-tally-prime-shortcut-keys-list ("PDF invoice to Tally").
- Undo: paragraph before and after for every changed post is in `aeo_rec_tasks.agent_before`.
- 7 Dec 2026: reply-safety check. Ashish was not queued. Three repliers (Utsav, Kapil, Anuj Negi) were in the sender's queue; the 10:55 IST run skipped all three ("already a reply from this profile") and sent the follow-up to the other five. Owner's rule restated: a replier is removed from the automated queue in the same run the reply is found. Written into `docs/agents/outreach-agent.md` as four steps (rebuild lead sheet, check queue, confirm the sender's reply check is on or stop it, read the next sender log). PhantomBuster's own queue file cannot be edited by us.

## 8 Dec 2026: LinkedIn people for outreach tasks that had none

- Starting point: 51 of 97 active outreach tasks had no LinkedIn person. Outreach is on LinkedIn only (owner, 8 Dec), so an email address alone does not count.
- Widened the search from "author of the page" to anyone at the site who could act on it (editor, marketing, founder), using Apollo. Unlocked 30 people (30 credits).
- 8 tasks got a new person, message drafted with the locked wording: softwareconnect.com ×2 (Managing Editor), inventiva.co.in (Founder), scryai.com (Products & Marketing Manager), getclustr.ai (Marketing Strategy & Brand Lead), startupcfo.ai (Founder & CEO), startupstash.com (Head of Marketing), dizilus.com (Founder). Other people unlocked at the same site are listed in `contact.linkedin_note` as fallbacks.
- elixir-books.com: only a marketing intern was found. Attached as "Likely", so the lead sheet leaves them out.
- 4 tasks reuse the person already on another task for the same site (no second message): elitemindz.co, itechguides.com, lilachbullock.com, finodeal.com (Replied, owner handles).
- Still without a person: 38 tasks, all small affiliate or directory sites with nobody listed in Apollo.
- Not done: the PhantomBuster lead sheet was not re-uploaded. The 7 new people get a connection request only when the sheet is next rebuilt and uploaded.

## 8 Dec 2026: Domain Rating on every outreach site

- Added Ahrefs Domain Rating (free lookup, no units) for all 77 shortlisted outreach sites. Stored on each outreach task as `contact.dr` with `contact.dr_checked`; shown as the first row of "Outreach contact" on the dashboard.
- Spread: 15 sites at DR 50 or more, 9 at 30 to 49, 21 at 10 to 29, 32 below 10 (10 of them at 0).
- DR is a snapshot from 8 Dec; nothing refreshes it yet.

## 8 Dec 2026: outreach limited to Domain Rating 50 and above for now

- Owner's decision: prioritise sites with Domain Rating 50 or more. 15 of the 77 shortlisted sites qualify.
- `scripts/outreach/phantom_leads.py`: a person not yet sent a request is held out of the lead sheet when the site is under 50; rows are ordered by rating. People already in a sequence are not removed.
- Lead sheet rebuilt and uploaded: 32 people. Added softwareconnect.com (67), inventiva.co.in (66), startupstash.com (66). Held: scryai.com (46), getclustr.ai (28), startupcfo.ai (13), dizilus.com (0).
- State of the 15: 10 already in a sequence, 3 newly queued, 1 replied (outrightcrm.com, owner handles). hackceleration.com (57) has no LinkedIn person.
- Rule added to `docs/agents/outreach-agent.md`.

## 8 Dec 2026: data on the 40 most-cited YouTube videos

- Pulled for the 40 videos Google AI Overviews cite most (10 runs): views, likes, length, date, description, channel size (free, through the owner's YouTube connection on treg) and transcripts (ScrapeCreators through treg, $0.07; 39 of 40 had one). Metadata saved in `data/video/cited_videos_2026-12-08.json`; transcripts are not in the repo.
- Findings: median 3,565 views; 22 of 40 under 5,000 views and 11 under 1,000. 16 channels under 10,000 subscribers, 8 under 2,000. 20 published in 2026, 14 in 2025. Length is spread: 6 under 2 minutes, 11 at 2 to 10, 14 at 10 to 25, 9 over 25. 27 have a description over 1,000 characters; 12 have chapters. None names AI Accountant (one description lists an "AI Accountant Pro", not confirmed as us).
- The most-cited video is a 20-second Short with 1,766 views and no transcript, so Google is citing it on title and description.
- Proposed grouping of the 47 video tasks into 8 videos (one task, manufacturing accounting software, left alone): AI in Tally (6), purchase bills into Tally (7), bank and card statements into Tally (5), AI tools for CAs (6), accounting automation explained (8), invoice OCR (5), accounts payable and reconciliation (6), owner's view of Tally (3). Not yet approved by the owner.

## 8 Dec 2026: first video made, "Bank statement to Tally"

- Picked the bank-statement group (Y-K043, Y-K110, Y-K111, Y-K112, Y-K057) as the first video. Length 1 min 53 s, 1920×1080, 30 fps. Format as the owner asked: synthetic presenter in a circle at the bottom right, slides built from real product screens, word-timed captions, quiet music.
- Screens come from the test account (owner: "everything is safe to publish"). The test company had no bank data, so a sample ICICI statement of 24 transactions was made and uploaded. Result used in the script: voucher type suggested for all 24, ledger for 21. The script follows what the app shows, including "scanned PDFs are not supported", which differs from the product-facts file.
- Changes left in the test account: ICICI ledger mapped to Bank / ICICI; the sample statement uploaded; voucher numbers on 7 entries; one ledger picked by hand; 6 entries marked accounting ready. Sync to Tally was not pressed.
- Stack: ElevenLabs for voice (with per-word timings) and music; HeyGen Avatar IV for the presenter (6 clips through OpenRouter, 1 through ElevenLabs when the OpenRouter key hit its cap); own HTML + GSAP + Playwright + ffmpeg renderer in `video/`. Remotion was not used because it needs a paid company licence. Text renders in Inter because Helvetica Neue is not on the build machine.
- Spend: OpenRouter about $4.80 (96 s of presenter at $0.05 per second); ElevenLabs about 11,070 credits (about $2 at the plan's rate).
- Not done: nothing uploaded to YouTube; dashboard video tasks unchanged. Title, description, chapters and tags are in `video/bank-statement-to-tally/youtube.md`.

## 8 Dec 2026: "Bank statement to Tally" uploaded to YouTube as private

- Owner asked to publish through treg. Uploaded to the AI Accountant channel (@ai_accountant) with title, description, chapters, tags and the custom thumbnail: https://www.youtube.com/watch?v=J0rFdKB6Mis
- It is private, not public. The plan was private first, then switch to public after checking; the switch was refused because the treg YouTube connection can upload but cannot edit a video. Making it public is one change in YouTube Studio, or a second upload with `--privacy public` (leaves this private copy behind).
- The "altered or synthetic content" flag was sent with the upload but YouTube does not report it back, so it needs a look in Studio.
- A first attempt through treg's MCP tool opened an upload session without returning its address, and the next attempt hit YouTube's shared daily upload limit on treg's Google project for a few minutes. `scripts/video/youtube_upload.py` now does the upload over treg's HTTP route.
- A copy of the video and thumbnail is in the Supabase bucket `blog-images/video/`.

## 9 Dec 2026: video agent, owner decisions and checks

- Owner made the first video public (checked 9 Dec: public, 29 views).
- Owner decisions: the video agent is fully automatic, one video a day; tasks are grouped (one long video answers several video tasks); each keyword also gets its own Short with its own title and description.
- Shorts checked: a vertical 1080x1920 Short (71.5 s, steps 1 to 4) was rendered from the first video's existing voice, presenter frames, screenshots and music by re-laying out the same composition, with the camera following the highlights. Nothing new was generated, so the extra cost was nil; render 89 s. Sample not uploaded.
- Why Shorts are worth it: in run R20261207-S1, YouTube was an AI Overview source on 79 of 122 keywords (264 of 488 searches), and 74 of the 556 YouTube source links were Shorts.
- Presenter prices on OpenRouter (9 Dec): Avatar IV $0.05/s, Avatar 6 Turbo $0.05/s, Avatar 6 $0.10/s. No cheaper lip-sync model, so the saving has to come from fewer presenter seconds, not a cheaper model.
- Cost per long video of about 2 minutes: presenter about $4.25 with a reused outro clip, voice about $0.30, music nil from a reusable library; about $4.55. A 3-minute video is about $8.
- Open before the agent can run unattended: OpenRouter key has $5.20 left; the test-app login must be added to the environment by the owner; a per-video and monthly spend cap must replace "ask before paid calls"; the grouped backlog is about 12 long videos, so a daily run needs a second source of topics after about two weeks.
- Leads note (same day): free-trial form leads whose first visit came from Google search, by HubSpot: 82 of 331 in November, 30 of 116 for 1 to 9 Dec. 53 leads since 1 Nov have no browser record in HubSpot ("Offline"), 27 of them in December. The form's own hidden fields arrived on 446 of 447 leads, so a first-visit and submitting-visit source captured the same way would close that gap. Not built.
- AI Overview click marker (`#:~:text=`): ruled out. 0 of 3,528 captured searches with an AI Overview (13 Nov to 7 Dec) had it on an AI Overview link; it appears only on "Read more" links of ordinary results.

## 9 Dec 2026: video agent built and scheduled

- Scheduled task "AEO video agent" created: every day at 2:17 pm IST, a fresh session that follows `docs/agents/video-agent.md`. First run 10 Dec. The time is just after YouTube's daily upload allowance resets (1:30 pm IST).
- What a run does: publishes anything an earlier run left parked, picks the next group of video tasks from `video/groups.json` (18 groups, bank statement done, TallyIra on hold), captures any missing screens from the test account, writes the script and spec, makes the voice (ElevenLabs) and presenter clips (HeyGen Avatar IV through OpenRouter), renders one long video plus one vertical Short per task from the same material, runs a gate, uploads everything as public, reads each upload back, and marks each task Live on the dashboard with its links. A task is marked only when its own Short is live.
- Reuse to hold the cost down without changing quality: screen sets, the presenter still, the music bed and a fixed closing scene (voice and presenter clip, made once for $0.41) are kept in Supabase storage under `blog-images/video/lib/` and reused by every video. The engine in `video/engine/` draws any video from a spec file, in wide and tall layouts.
- Limits written into `video/config.json` (proposed by Claude, not yet confirmed by the owner): $9 per video, $250 a month, stop when the OpenRouter key has under $10 left, narration at most 165 seconds.
- Gate (`scripts/video/gate.py`): no rupee price, no test-app address, no unsupported claims, chapter on every scene, length ranges, loudness, black or frozen picture, thumbnail, YouTube copy rules, every task covered by a Short.
- New in the database: table `aeo_video_runs` (ledger of runs, spend and links) and functions `aeo_video_run_save` and `aeo_video_task_live`.
- First video's three Shorts (Y-K043, Y-K110, Y-K111) rendered and checked: 71.5 s, 46.3 s, 33.8 s. Not live yet: YouTube refused the uploads with "Video Uploads per day" exceeded. The allowance belongs to treg's shared Google project, so other users can use it up. The files are parked in storage and the next run uploads them first. Tasks stay as they were until then.
- Because of that limit `publish.py` now always parks the finished files first, then publishes every parked run oldest first, and a day whose parked files cannot go up makes no new video.
- Needed from the owner before the first run: add the ElevenLabs connector to the scheduled task (it could not be attached from here), add the test-app address, email and password to the environment as `AIA_TEST_URL`, `AIA_TEST_EMAIL`, `AIA_TEST_PASSWORD`, confirm the spend limits, decide on the TallyIra group.
- A trial run of the runbook on the purchase-entry group is in progress; result to follow.
- Test-app login for the video agent (owner, 9 Dec: "add it somewhere yourself, not a privacy issue"): stored in a private Supabase storage bucket, `agent-private`, readable only with the service-role key. It is not in the repository and not reachable by a public link (checked). `pick.py` and `app.js` read it themselves when the environment has no login set; a fresh login from it was tested and works.
- Found while checking: scheduled sessions have no treg sign-in, so the YouTube upload would be refused there, and the 9 Dec "AEO recommendations refresh" run stopped for the same reason ("invalid token"). Fix is one setting only the owner can make: a network secret for `treg.to` with header `X-Treg-Token` on the Default environment. The secure form could not save it from this session. `scripts/recs/gsc_call.py` now takes the proxy route when the treg command is not signed in.

## 9 Dec 2026: MQLs (deals with Deal Source = AiA-Organic), November and December to date

- Owner's definition: an MQL is a deal whose Deal Source is organic. The HubSpot deal property is `deal_source` (the other one, `deal_source_aia_us`, is empty on every deal in the period).
- Deals created 1 Nov to 9 Dec 2026 with Deal Source "AiA-Organic": 503. November 370, December (1 to 9) 133. By pipeline: AiA 461, AiA Enterprise 42. A further 13 deals carry "VA-Organic" and are not counted.
- By week starting Monday: 26 Oct (1 Nov only) 6, 2 Nov 77, 9 Nov 97, 16 Nov 80, 23 Nov 96, 30 Nov 95, 7 Dec (three days) 52.
- For scale, all deals in the period: 6,182, of which AiA-Meta Ads 5,255, AiA PLG Signup 98, AiA-GAds 73, no source 238.
- HubSpot's own first-visit source on those 503 deals: Referrals 110, Organic Search 100, Offline 99, Direct 82, Organic Social 52, Paid Social 31, Other Campaigns 22, AI Referrals 6, Paid Search 1. So "AiA-Organic" as a deal source is wider than "came from Google search".
- Dashboard: video tasks now show "Live on YouTube since" and a watch link; deployed and checked on the live site.
- Video agent safety check added (9 Dec): before picking a topic or uploading, the scripts read one known video through the YouTube connection. If the connection is not signed in, the run stops there with nothing spent and nothing uploaded.

## 9 Dec 2026: trial run of the video agent, second video built

- A subagent followed `docs/agents/video-agent.md` from start to the gate for the next group, purchase entry (Y-K046, Y-P074, Y-P073, Y-K107), without help. Result: long video 123.4 s, "Purchase Entry in Tally from a PDF Bill: One Bill or Many (Step by Step)", and three Shorts (73.2 s, 40.0 s, 45.2 s). Gate passed, loudness about -15.5 LUFS. One render round.
- Spend: $5.78 (presenter $5.45 for six clips, voice about $0.30). Run id V20261209-purchase-entry.
- Parked for upload with the first video's three Shorts. Both go up at the next scheduled run (10 Dec, 2:17 pm IST), provided the treg key is in place by then.
- What is visible in this video and worth the owner's look before it goes up: the bill shown is a real scanned invoice from the test account. Contact details, the customer block, bank details and the GSTIN field are covered. Still readable: the supplier's name (Stella Industries Limited), item descriptions and amounts, and vendor names in the bills list (Tracxn Technologies, Dinesh Exports, Sona Textiles, Vishnu Fabrics). Kept under the owner's earlier decision that everything in the test account is safe to publish.
- Runbook changes from the trial: make a sample document rather than showing a real one where a document must be uploaded; use the product's own menu and button names; look at the contact sheets once before paying for presenter clips; how to check exact moments and why a Short may not show an element; thumbnail picture is a presenter frame chosen after the presenter step; headline limit set to 24 characters everywhere; scene count four to nine.
- Screen set `purchase` (11 screens) added to the shared library for later videos (invoice OCR, accounts payable).

## 9 Dec 2026: video agent live

- Owner added the treg key as a network secret on the Default environment (host `treg.to`, header `X-Treg-Token`). Checked: a call with a placeholder token now reaches YouTube. This also unblocks the "AEO recommendations refresh" task, which stopped this morning for want of it.
- Test firing of the scheduled task in a real scheduled session (no spend): it cloned the repository, reached YouTube through treg, found the test login and passed the preflight. The queued uploads were refused only by YouTube's daily upload limit, which resets at 1:30 pm IST.
- Schedule moved from 2:17 pm to 1:37 pm IST, to run sooner after the reset because the allowance is shared with other treg users.
- Queue for the 10 Dec run: three Shorts of the bank-statement video, then the purchase-entry long video and its three Shorts, then a new video (AI for Tally Prime).

## 11 Dec 2026: product pages in search and AI answers; video run check

- Owner asked how the product pages are doing. Search Console, 11 Nov to 8 Dec against the 28 days before: the six `/products` pages together got 75 clicks and 6,951 impressions (47 and 7,369 before), average position 17.6 (26.8 before). The whole site got 9,577 clicks in the same period, so product pages are under 1% of search clicks.
- By page (clicks, impressions, position; previous clicks in brackets): bookkeeping-automation 25, 6,122, 17.7 (22); gst-reconciliation 44, 446, 13.8 (18); vendor-bill-matching 4, 129, 12.1 (4); mis-reporting 1, 168, 27.8 (2); manufacturing-accounting-software 1, 85, 14.4 (1); hospitality 0, 1.
- Almost half of bookkeeping-automation's impressions are the brand search "ai accountant" (2,929), where the home page takes the click. GST reconciliation is the only product page gaining on non-brand searches ("ai for gst", "gst ai tool", positions 4 to 8, small volumes).
- AI answers, run R20261211-S1: of our links inside Google's AI answers, 151 go to the blog, 24 to resources, 23 to the home page, 12 to `/gst-recon` and 2 to a product page (bookkeeping-automation, one keyword). Answers citing a product page: ChatGPT 4, Gemini 3, Perplexity 10, against roughly 160 each for the blog.
- Lead journeys, same 28 days (counts only): 5,639 contacts had a tracked page view; 58 saw a product page, 49 a blog post, 354 the home page. Nearly all the rest saw only ad landing pages.
- Page checks: five of six product pages carry FAQ and software markup. `/products/bookkeeping-automation` and `/products/hospitality` have no main heading (H1); hospitality's title is only "Hospitality" and it has no markup; the manufacturing page's title has no brand name. No product page links to a blog post. 15 of our 20 most-cited blog posts link to a product page from the article. There is no product page for bank statement to Tally, the topic with the most demand.
- Nothing changed on the website from this check.
- Video agent, checked after two scheduled days: the 10 Dec run uploaded both queued sets and made a new video. Live: bank statement (long plus 3 Shorts), purchase entry (long plus 3 Shorts), "How to Use AI in Tally Prime" (long plus 1 Short, $4.29). Total three long videos and seven Shorts.
- Fault found and fixed: four video tasks (Y-K043, Y-K110, Y-K111, Y-K107) were still "To do" although their videos were public. The 10 Dec recommendations rebuild had switched them off five hours before the upload, and the marking function skipped switched-off tasks. The function `aeo_video_task_live` now marks the task and puts it back on the list; the four tasks are marked Live with their links. The run record's note is now rewritten when a run finishes (it still said "parked").
- Seen, not changed: the same rebuild switched off other video tasks that were in planned groups (for example "tally ai", "ai tools for tally prime"), so the 10 Dec video covered one search instead of four.

## 11 Dec 2026: results of the pages created from the dashboard

- Owner asked for wins from the pages we created. 38 new blog posts are live from "New page" tasks, most since 30 Nov. Updated or re-ranked existing pages (94 tasks) are not part of this count.
- Google's AI answers on the 29 buyer questions (tracked since 7 Dec; the posts for them went live 3 to 7 Dec): we are cited in 94 of 116 captures (81%) on 11 Dec, up from 62 of 116 (53%) on 7 Dec; named in 67%, up from 46%; cited on 25 of 29 questions. 21 of those questions cite one of the new posts, 16 of them in all four samples.
- Two tracked keywords also cite a new post in all four samples: "tally ira pricing" and "credit card statement entry in tally prime".
- The original 78 buyer keywords have not moved in AI answers: cited in 29% of captures on 11 Dec against 27% on 21 Nov (range 21% to 33%). Keywords where we rank in Google's top ten rose from 29 to 41.
- Assistants, 11 Dec: answers citing one of the new posts were ChatGPT 65 of 191 answers that cite us, Gemini 80 of 180, Perplexity 63 of 174. None before 29 Nov.
- Search Console, 13 Nov to 10 Dec, the 38 posts: about 117 clicks and 8,750 impressions; 27 posts already show on page one for at least one search. By week: 8 clicks (23 Nov), 69 (30 Nov), 48 in the first four days of 7 Dec. Strongest: vyapar-taxone-pricing 2,620 impressions at position 6.6; suvit-pricing 687 at 7.3; tally-docs-by-ira-free-or-paid 647 at 5.2; best-ai-accounting-software-for-startups 613 at 6.9 in four days; how-to-reconcile-gstr-2b-with-books 15 clicks at 5.1.
- Leads since 23 Nov (counts only): 7 contacts read one of the new posts, 3 of them as their first page; 41 contacts read any blog post.
- Weak spot: clicks. "vyapar taxone" showed 1,687 times at position 6.8 for 1 click.

## 11 Dec 2026: product page research (search demand, our pages, buyers, AI answers)

Owner's goal: product pages above 1,000 clicks a page, first page in Google and in AI answers, leads up several fold. Research limit $4 on treg; spent $0.80 (Google India results for 57 searches). REA SEO not used, by instruction. Ahrefs keyword calls were refused (plan is Free), so volumes come from the Google Ads based figures in the paid results and from Search Console. WhatsApp chats were not read. Working files are in the session scratchpad under `pp/` and are not in the repository.

Search demand, India, searches a month by job (upper bounds; the source overstates, for example "ai for accountants" shows 4,400 a month but Search Console recorded 144 impressions in 90 days):
- Purchase bill or PDF invoice to Tally 7,460; Excel to Tally 6,940; invoice OCR and payables 6,210; GST reconciliation 5,520; Tally on mobile 5,380; bank statement to Tally 4,700; Tally automation and AI 3,410; vendor reconciliation 2,670; bank reconciliation 1,420; manufacturing 360; hotel 320.
- Largest single buying search: "purchase entry in tally", 2,400.
- Free-tool searches are far larger: invoice generator 150,180, bank statement converter 50,030, HSN finder 34,310, TDS calculator 24,540.
- Rule-of-thumb click share (8% at rank 3, 25% at rank 1): no product job reaches 1,000 clicks a month for one page at rank 3; the range is about 270 to 600 for a whole job. Only free tools clear 1,000.
- Top three results across the 57 searches: product or feature pages 54 spots, free tools 36, guides 35, videos 18, lists 14. Winning product pages are single-purpose and named after the job. Google showed an AI answer on all 57.
- No product page of ours ranked for any of the 57. Our ranks come from blog posts and the home page.

Our pages (Search Console 11 Sep to 9 Dec):
- 90-day clicks: gst-reconciliation 91, bookkeeping-automation 74 (3 non-brand), vendor-bill-matching 9, mis-reporting 4, manufacturing 3, hospitality 0.
- Top 40 buying searches: Google picks a blog post for 25, the home page for 14, a product page for none. On 159 of 215 buying searches where a product page shows, another of our pages ranks above it.
- No product page exists for purchase bill to Tally under that name, bank statement to Tally, Excel to Tally, invoice OCR, payables or bank reconciliation.
- `/gst-recon` (old page) wins GST searches: 262 clicks, rank 1 to 2 for "gst reconciliation ai tool"; five of our pages compete on GST.
- No product page has a table or links to a blog post or another product page. The footer links to no product page. 21 of the top 60 blog posts (4,180 clicks) link to no product page. Anchor text uses internal names, not buyers' words.
- All six are indexed; no crawler blocks. Empty and test pages are indexed or in the sitemap (`/product-hub`, `/automated-purchase-bill-processing`, `/ca-mcp-page`, `/testing-page`, `/gads/untitled`).
- Fact mismatches with the facts file: "450+ clients" (file 500+); "Zoho Books or Tally" (file Tally only); manufacturing page says 98% accuracy, 2 to 3 days setup, 200+ bills (file about 95%, about 15 minutes, up to 100); `/gst-recon` shows a rupee price; hospitality promises a 14-day money-back guarantee; the bookkeeping page gives three accuracy figures.

Free tools (checked in this session): 23 resource and tool pages, 5,634 clicks in 90 days (GST late fee calculator 2,089, GST return status 763, bank statement converter 232 at position 13.5). Contacts from tools since 1 Oct: 531, with 4 deals and no customers; all 4 deals came from the bank statement converter.

Buyers (HubSpot, deals 1 Oct to 10 Dec, 9,153):
- Team size answered on 45%: 1 to 3 = 2,238; 3 to 5 = 600; 5 to 10 = 354; 10+ = 350. Teams of 5+ are 704 deals (17% of answers; 21% in Organic).
- Paid 39. Organic pays at 7 of 777 (0.9%), Meta at 24 of 7,501 (0.3%).
- Of the 704 deals from teams of 5+: 229 "yet to reach out", 81 did not pick up, 8 reached discovery, 7 trial, 1 quotation.
- What bigger teams ask for: 20 to 50+ purchase bills a day typed by hand; GSTR-2B matching in Excel; PO and GRN against invoice; bank entries and vendor statements; maker-checker and roles; branches and cost centres; director sign-off. Lost reasons (318): pricing 107, unresponsive 82, management did not agree 32.
- Meta ads, 12 Oct to 10 Dec, Rs 43.5 lakh, 1,788 leads: best message "500+ businesses stopped making accountants type bills by hand; 15-minute demo on your Tally" (644 leads, Rs 1,929 each); generic "automate accounting" worst (Rs 4,320).
- Only 36 deals saw a product page before the deal; none of the 22 Organic ones reached a demo. Page-view tracking covers 17% of deals.

AI answers (run R20261211-S1, 78 buyer keywords):
- Links cited by Google: vendor blog posts 27%, competitor product pages 18%, YouTube 16%. Our product pages: none. We are absent on 52 of 78; on 48 of those a competitor product, home or tool page is cited.
- Assistants on 58 buying prompts name us in 26% (ChatGPT), 51% (Gemini), 52% (Perplexity). Sources they cite: list posts 808, competitor product pages 745, our blog 324, our product pages 29.
- Answers compare on GST (83%), built into Tally or separate (72%), setup (71%), price (70%), posts to Tally (68%), who it suits (68%). Cited competitor product pages: median 1,705 words, plain answer at the top on 14 of 16, FAQ on all, steps on 11, a price or plan on 11. Ours: median 1,098 words, price or plan on 2 of 6, steps on 2.
- Errors about us in answers: invented prices, Zoho Books support, "3,000 businesses", "3-day trial", approval workflows.

Reading: 1,000 clicks a month is not reachable for a single product page from buying searches at rank 3. Realistic for product pages as a set is 1,000 to 1,500 a month within about three months (from 75), with the bank statement page the one candidate for 1,000 alone if it carries the converter tool. Generic calculators bring clicks but not deals. No site change was made; proposals are with the owner.

## 11 Dec 2026: "best ai tool for tally prime" on ChatGPT, owner's test against our captures

- Owner asked ChatGPT this prompt 3 to 4 times in an incognito tab and was never shown AI Accountant, while the dashboard showed us named in 2 of 3 answers on 11 Dec.
- Checked with 8 fresh captures of the exact prompt (same capture service, India, about $0.016): named in 2 of 8, at positions 3 and 4. Every answer puts Tally's Docs by Ira first, AutoTally.ai second (8 of 8) and KolossusAI in the list (8 of 8).
- History for this prompt on ChatGPT: named in 22 of 26 answers from 17 Nov to 3 Dec; 4 of 14 since 7 Dec (0 of 3, 2 of 3, 2 of 8). AutoTally.ai first appeared on 7 Dec; KolossusAI on 29 Nov.
- Sources in the 8 answers: tallysolutions.com 8, kolossusai.in 8, autotally.ai 7, taxone.vyapar.com 6, tallykipathshala.com 5, numbro.co 5 (a "Tally AI tools compared" post, which does name us), aiaccountant.com 4.
- Reading: the owner's observation is right. Three samples a run is too few to show a prompt as won; the 11 Dec figure was a lucky draw. Both newcomers are cited by their home pages, whose titles are plainly about AI for Tally.

## 11 Dec 2026: email to the-ai-future.com (task O-f892fdf4)

- The author replied on LinkedIn asking to be emailed. Owner sent the email on 11 Dec to the site's address: asks for a place in "Best AI bookkeeper tools in 2026" and offers a link from our blog in return. No payment (owner's call: the site's domain rating is low; Ahrefs shows ours at 49 and theirs at 16).
- Task note updated with the date and what was offered. Status left at To do. No automatic LinkedIn follow-up goes to him because he replied.
- Reminder set for 16 Dec, 10:30 am IST, to check for a reply.
- Open: which of our blog posts would carry the link to his site.

## 14 Dec 2026: techstory.in placement live (task O-01ff55c6)

- Rohan Mathawan (techstory.in, Domain Rating 72) added AI Accountant to "Top 10 AI Tools for Accountants" (`https://techstory.in/top-10-ai-tools-for-accountants/`), the list Perplexity cites in 3 of 3 answers on one tracked question.
- We supplied the entry copy (heading "AI Accountant: AI Bookkeeping Automation for Tally", about 150 words, a "Best for" line, no price) and a 16:9 image (logo, four-step flow, four figures from the company facts file), both matched to the format of the other entries on the list.
- Link check, from the owner's screenshot of the page code: anchor text "AI Accountant" to `https://www.aiaccountant.com/`, `rel="noopener"` only, so the link is followed and not marked sponsored.
- Terms: paid placement, $60, agreed on LinkedIn from Wasif's account. Payment was pending when this was written. Not yet confirmed in writing: that the placement is permanent and stays at number 1. The message asking for that confirmation, approved on 11 Dec, was never sent; the owner handled the conversation.
- Task O-01ff55c6 is now Live with LinkedIn stage "Listed", the page address, and a note with the points above.
- Not checked by us: the entry's position on the page and the rest of the copy, because techstory.in refuses automated readers (HTTP 403). To watch: whether Perplexity starts naming us on the question that cites this list, from the next run onwards.

## 14 Dec 2026: banner wording for live outreach tasks (task O-01ff55c6)

- The owner pointed out that the live task read "Drafted by the Webflow agent on ." although the placement was won by Wasif's LinkedIn outreach, run by the outreach agent.
- Database: the task's agent is now "Outreach agent" (was empty, so the page fell back to "Webflow agent").
- Code: `dashboard/components/rec-board.js` now has its own wording for outreach tasks that are live: "Live since <date>. Won through LinkedIn outreach from Wasif's account, run by the Outreach agent." Committed and pushed (1d48b55).
- Not live yet: the dashboard is not rebuilt by a push (GitHub shows no Vercel deployments on the repository), and this session has no access to the Vercel team, so it could not be deployed from here. Until it is deployed the page reads "Drafted by the Outreach agent on ." An access link for the Vercel team was sent to the owner.

## 15 Dec 2026: Recommendations tab gets a "By task" view with filters

- Asked for by the owner: a way to see the tasks done for website, YouTube or outreach, and done or pending.
- The Recommendations tab now has two views: "By prompt" (as before) and "By task".
- By task shows one card per channel (done out of total, in progress, not started; a click filters to that channel), status buttons (All, Done, In progress, Not started, Dropped) with counts, a channel dropdown, and a table of the tasks with channel, type, status, date and assignee. A click on a task opens it as before.
- Status rules: Done is a page or video that is live, a task marked done, or a listing won through outreach. In progress is a draft waiting for review, or outreach from "Request sent" to "Replied". Dropped is outreach that ended as Left out, No response or Declined. Everything else is Not started.
- With the Done filter the newest live task comes first. The view and filters are kept in the address, for example `/recommendations?view=tasks&channel=Website&status=done`, so a filtered list can be shared.
- Files: `dashboard/components/rec-board.js`, `dashboard/app/recommendations/page.js`, `dashboard/app/globals.css`.
- Checked: the app builds, and the view was tested in a browser with sample data at desktop and phone width (filters, counts, address, opening a task). Not checked against the live database, and not deployed: this session still has no access to the Vercel team, so the live dashboard does not show it yet (same for the banner wording fix of 14 Dec).

## 15 Dec 2026: techimply.com outreach tasks discarded

- Owner's instruction: discard the tasks for the techimply.com contact. Two tasks, one LinkedIn conversation: O-b1365bac ("Best ai accounting software") and O-8965729e ("20 Best Accounting Software for Manufacturing"). Domain Rating 73; stage was Replied; our last message (7 Dec) asked for the site's metrics.
- Both tasks are switched off, set to "Left out", and carry `contact.discarded` (date, by the owner, reason) and a note. Nothing was deleted; the earlier stage is kept in `contact.li_stage_before`.
- `scripts/outreach/set_stage.py` now skips a discarded task, so the daily LinkedIn sync cannot move it back to Replied; `scripts/outreach/phantom_leads.py` leaves discarded people out of the lead sheet; the outreach agent's runbook says the same.
- Known limit: if a later run still cites these pages, a recommendations rebuild switches the tasks on again, shown as "Left out" (the same as other left-out sites). The rebuild function was not changed.
- Nothing was changed in PhantomBuster. The person had replied, so no automatic follow-up was queued for them.
- Same day, owner's question on Domain Rating coverage: the 8 Dec check covered the 77 shortlisted sites only (those with a LinkedIn profile lookup). 55 active and 54 retired outreach sites were never shortlisted and have no rating.

## 15 Dec 2026: Domain Rating on every outreach site (the 108 that had none)

- Owner asked for the Domain Rating of all outreach sites. The 8 Dec check had covered 77 sites; 108 sites (55 active, 53 retired) had none. All 108 were looked up in one free Ahrefs call (no units) and stored on 122 tasks as `contact.dr`, with `contact.dr_checked` 15/12/2026. The 77 earlier ratings are still the 8 Dec snapshot.
- All 185 sites now: 41 at 50 or more, 28 at 30 to 49, 48 at 10 to 29, 68 below 10.
- Active sites (116): 28 at 50 or more. 13 of them were already in outreach (techstory.in listed, outrightcrm.com replied, 4 followed up, 7 request sent). 15 are new and not contacted: aijourn.com 78, worldmetrics.org 78, financial-cents.com 76, tools.launchllama.co 75, lido.app 73, reducto.ai 69, spendflo.com 67, bestreviews.net 63, getswipe.in 63, hyperverge.co 63, buildlist.io 59, insidea.com 59, cellcog.ai 58, entri.app 53, volopay.com 50.
- Retired sites at 50 or more (13): medium.com 94, pcmag.com 91, dev.to 91, techrepublic.com 89, webtel.in 77, techimply.com 73 (discarded), resources.rework.com 71, becker.com 70, profitbooks.net 63, zoneandco.com 60, linuxunplugged.com 57, hackceleration.com 57, ebool.com 50. medium.com and dev.to are open publishing platforms.
- None of the 15 new active sites has a contact or a LinkedIn profile yet, so none is in the Phantom's queue. Site type (publisher, vendor blog, directory) is not recorded for them either.

## 15 Dec 2026: the 15 new Domain Rating 50+ sites, 7 queued for LinkedIn outreach

- Owner: "make them ready and queue them for outreach agent and start reaching out to them" (the 15 active sites rated 50 or more that had not been contacted; 17 tasks).
- Finding the person. Apollo's people search (free) listed staff for most of the sites, but revealing a profile was refused: Apollo has paused lookups on the account over a failed payment. No Apollo credits were spent. The project's search tool (treg) is not installed in this session's container. So profiles were taken only from what the sites publish themselves (article author details, author pages, About pages) and from two people Apollo already holds as saved contacts.
- 7 sites have a confirmed profile, a drafted message (stage "Message drafted"), a note, a relationship and a site type: financial-cents.com 76 (head of marketing; the page is bylined to the co-founder), tools.launchllama.co 75 (founder), spendflo.com 67 (page author, demand marketing lead), bestreviews.net 63 (page author), insidea.com 59 (founder and page author), cellcog.ai 58 (founder and page author), volopay.com 50 (SEO content writer).
- 8 sites (10 tasks) have no person yet; the lookup result and the names Apollo lists are in `contact.linkedin_note`: aijourn.com 78 (page is a paid press-release feed; founder's profile not on the site), worldmetrics.org 78 (author has no profile anywhere found), lido.app 73 (2 tasks), reducto.ai 69, getswipe.in 63 (2 tasks; a competing billing app), hyperverge.co 63 and entri.app 53 (page author is known by name, profile not found), buildlist.io 59 (a self-serve directory: listing is by submitting on the site, free with their badge or paid; no outreach needed).
- Lead sheet: rebuilt with `phantom_leads.py` and uploaded over the Phantom's lead-sheet file at 19:39 IST. 36 rows (32 before): the 7 new people added; 3 removed by the standing rules (techimply.com discarded, techstory.in listed, the-ai-future.com replied). Every other row is unchanged apart from the task-key column. The previous sheet is kept as a backup in the session scratchpad only.
- Nothing was changed in PhantomBuster and it was not launched. It reads the sheet at its next run (Wednesday 16 Dec, 10:18 IST) and sends at most 10 connection requests a day, so all 7 should go out that day.
- Script changes: `linkedin_messages.py` names tools.launchllama.co as "launchllama" (it used the first label, "tools"), and now leaves people at "Request sent" or "Connected" untouched: this run had renamed the page in the stored message for people on five sites waiting on a request, because the task order had changed since 8 Dec. Those stored messages were put back exactly as before. `outreach_notes.py` now treats a person whose role is editor as an editor, not the author (softwareconnect.com). The notes script refreshed the "cited by" counts in 39 existing notes and wrote notes for 85 tasks that had none.
- Open: the 8 sites without a person need Apollo's billing fixed (about 8 credits) or the search tool; expect a price from tools.launchllama.co (it sells featured listings) and possibly bestreviews.net.

## 16 Dec 2026: weekly organic MQL goal, weeks 1 and 2

The owner's December goal is 300 MQLs and 10 links, tracked weekly. MQL here means a HubSpot deal whose Deal Source is "AiA-Organic", counted by deal create date.

| Week | Goal | Actual | Cumulative goal | Cumulative actual |
|---|---|---|---|---|
| 1 (30 Nov to 6 Dec) | 52 | 95 | 52 | 95 |
| 2 (7 Dec to 13 Dec) | 66 | 104 | 118 | 199 |
| 3 (14 Dec to 20 Dec), first two full days | 72 | 21 | 190 | 220 |

- Week 2 by day, 7 to 13 Dec: 24, 19, 12, 17, 12, 13, 7 (14.9 a day against a goal of 9.4).
- Week 2 by pipeline: AiA 89, AiA Enterprise 14, Virtual Accounting 1.
- Not counted: 118 deals created in week 2 have no Deal Source at all, and 50 are "AiA PLG Signup".
- Day boundaries follow HubSpot's own date handling; the account time zone was not checked.

## 16 Dec 2026: outreach plan for 15 placements a month at Domain Rating 50+ (planning only, nothing changed)

The owner's new goal: 15 placements or backlinks in a month from Domain Rating 50+ sites that are cited under our prompts, with email as the first channel and LinkedIn as the second.

**Where outreach stands (each person counted once):** 36 contacted on LinkedIn, 14 accepted, 7 replied, 1 listed (paid). At Domain Rating 50+: 13 contacted, 6 accepted, 2 replied, 1 listed.

**What the tracked prompts produce (runs of 3, 7, 11 and 15 Dec):**
- 242 items are tracked: 122 Google keywords and 120 assistant questions.
- They cite 2,681 different domains. Only 202 became outreach sites, and only those 202 have a Domain Rating on record; 39 of them are 50+.
- Assistant questions surface the sites: 187 of the outreach sites and all 35 of the Domain Rating 50+ ones seen in these runs. Google keywords surface 35 and 5.
- New sites slow down as prompts are added: Domain Rating 50+ outreach sites grow roughly with the number of prompts to the power 0.41 (30 prompts find 12, 120 find 26, 242 find 35). Projected for the same kind of prompt: 500 find about 48, 1,000 about 63, 2,000 about 84.
- A random sample of 350 of the 2,493 cited domains that are not outreach sites was rated (Ahrefs free tool): 36% are Domain Rating 50+, but most are vendors, competitors, platforms and government sites. About 4% to 7% look like sites that publish lists or take listings (directories, trade publishers), which suggests roughly 80 to 170 more candidates before their pages are checked.

**Conclusion:** adding prompts alone cannot reach 15. Under today's rule 150 eligible sites would need about 6,500 prompts. The plan is to re-screen the domains already cited, then run a one-off discovery batch of about 500 more assistant questions (about 750 in total), which should give roughly 160 eligible Domain Rating 50+ sites. 15 placements from 160 sites needs about 1 in 10 to convert; our record so far is 1 in 13 at Domain Rating 50+, and that one was paid.

**Also needed:** a sending mailbox and sequence for email, named email addresses (28 of the 41 Domain Rating 50+ sites have an address on record, 10 of them a named person), an offer (paid placement budget or a link exchange), a rule on whether paid and nofollow links count, and replies answered within a day.

## 18 Dec 2026: two-week check on the 4 Dec title rewrites could not be run

- **What was due:** compare Search Console impressions, clicks and position for `/blog/best-accounting-software-for-small-businesses-in-india` and `/blog/voucherit`, 5 to 17 Dec against the 14 days before 4 Dec, and apply the revert rule.
- **Why it did not run:** no route to page-level Search Console data today.
  - The Search Console connector has used all 35 free data pulls for December (second month at the cap). It resets on 1 Jan 2027, 00:00 UTC. The paid plan is EUR 4.99 a month.
  - The treg command the project's own scripts use is not installed in this session.
  - The Ahrefs plan does not include its Search Console reports.
  - Supabase holds no page-level Search Console data.
- **Decision:** nothing reverted and nothing published. The revert rule needs both a 20% impressions drop and a position loss of more than 1.5, and neither could be measured.
- **Weak signals only (not a substitute):** the site's best rank on the tracked "accounting software" keywords did not fall between the runs of 3 Dec and 15 Dec ("best ai accounting software" 4 to 3, "ai accounting software" 2 to 1), and the owner's Search Console screenshot of 16 Dec shows site-wide clicks up 26% and impressions up 30% over 28 days. Neither is specific to the two pages.
- **Next:** the four-week check is already scheduled for 1 Jan 2027, 05:00 UTC, five hours after the connector resets; it can cover both windows. Sooner needs either the paid plan or the owner reading the two pages' numbers from Search Console.
- **Side effect to watch:** the Webflow agent uses the same Search Console connector, so any step of its run that reads Search Console is also blocked until 1 Jan.

## 19 Dec 2026: handover file added; the 1 Jan check moved to its own session

- **Why:** the owner is closing the long working session and starting a new one, and wants nothing of the AEO setup to depend on the old chat.
- **`CLAUDE.md` added at the top of the repository.** A new session reads it on its own. It holds the owner's standing rules (website, outreach, video, leads and personal data, secrets, deliberate limits), where everything lives, the scheduled tasks, and the open items on this date.
- **Scheduled tasks checked.** The four recurring agents (recommendations refresh, Webflow, outreach, video) each start a fresh session per run and were not tied to the old chat. Nothing was changed on them.
- **Title rewrite check of 1 Jan 2027.** It was the only task set to run inside the old chat. A replacement, "Title rewrite check, week 4 (own session)", was created for the same time (1 Jan 2027, 05:00 UTC) and starts its own session; the old one was switched off, not deleted. The replacement also covers the 18 Dec check that could not run.
- **Not done, needs the owner:** the replacement was saved without connectors, because the session that created it could not grant any. Until the Search Console and Webflow connectors are added to that task, it will run, find no Search Console access, change nothing and report that.

## 22 Dec 2026: outreach agent paused by the owner

- **Owner's instruction:** "Stop the outreach agent ops for now."
- **Done:** the scheduled task "AEO outreach agent" (weekdays 12:47 and 18:47 IST) is switched off, not deleted. Its last run was today at 18:51 IST. Turn it back on to resume; nothing else about it changed.
- **Not changed:** the PhantomBuster outreach Phantom ("AEO outreach: get listed (Wasif)"). It still runs hourly on weekdays, 10:18 to 18:18 IST, with up to 10 connection requests a day and two automatic follow-ups. With the agent off, replies are no longer recorded on the tasks and repliers are no longer taken out of the lead sheet. Pausing the Phantom is waiting on the owner's go-ahead.
- **Requests today (22 Dec):** none. The Phantom's result list shows 44 requests in total, the last 7 on 16 Dec; no request, first message or follow-up is dated today. Its latest run (18:18 IST) reports 44 sent, 18 accepted, 18 follow-ups (12 first, 6 second) and 10 replies.
- **Later the same day, owner: "Yes, pause the Phantom too."** The outreach Phantom ("AEO outreach: get listed (Wasif)") is switched from scheduled to manual launch, so it no longer runs on its own. Only the launch type changed: its saved schedule (weekdays, hourly 10:18 to 18:18 IST), messages, daily limit of 10, sending account and lead sheet are as they were. No run was in progress. To resume, set it back to "repeatedly" in PhantomBuster and switch the outreach agent's task back on together, so replies are recorded again before any follow-up goes out. The other four Phantoms (Auto Connect, Connections Export, Message Sender, Inbox Scraper) were already on manual launch and were not touched.

## 23 Dec 2026: weekly organic MQL goal, weeks 3 and 4

Same definition as 16 Dec: HubSpot deals with Deal Source "AiA-Organic", by deal create date (HubSpot's own day boundaries). Pulled 23 Dec.

| Week | Goal | Actual | Cumulative goal | Cumulative actual |
|---|---|---|---|---|
| 1 (30 Nov to 6 Dec) | 52 | 95 | 52 | 95 |
| 2 (7 Dec to 13 Dec) | 66 | 101 | 118 | 196 |
| 3 (14 Dec to 20 Dec) | 72 | 64 | 190 | 260 |
| 4 (21 Dec to 27 Dec), first two days | not set | 22 | | 282 |

- Week 3 by day: 10, 11, 12, 10, 6, 11, 4. First week below its goal (64 against 72), but the month stays well ahead.
- Week 4 so far: 21 Dec 9, 22 Dec 13; 23 Dec shows 0 at the time of the pull.
- Week 2 now counts 101, not the 104 logged on 16 Dec: 10, 11 and 12 Dec each lost one deal since then (source changed or deal removed). Not checked which.
- No goal for weeks 4 and 5 is in the log. 110 MQLs were left after week 3 (300 less 190); 18 more are needed from 23 Dec to reach 300.
- Links: 1 of the 10 for December (techstory.in, 14 Dec, paid). 13 outreach tasks are at Replied, none listed. Outreach is paused since 22 Dec.

## 23 Dec 2026: movements in runs R20261219-S1 and R20261223-S1

Owner asked for updates and wins. From `aeo_asst_run_metrics_v`, `aeo_aio_run_metrics_v` and `aeo_asst_prompt_metrics_v`; the brand-name check for 23 Dec was not confirmed.

- **Perplexity: best run so far.** Named 33.0% (28.0% on 3 Dec), cited 83.0% (63.8%); 88 of 106 questions cite us.
- **ChatGPT: named at its highest**, 17.0% (9.1% on 3 Dec, 13.5% on 15 Dec), 27 questions. Its citation rate (20%, from 40%) is not comparable: since 19 Dec the captures carry about 3.8 sources per answer instead of about 13, in both runs, which points to a change at the capture service.
- **Google AI Overviews: the 19 Dec drop was a one-off.** Cited 37.9% on 23 Dec (17.5% on 19 Dec, 42.9% on 15 Dec); named 39.6%, the highest so far (19.8% on 3 Dec). 58 keywords cite us, the most so far. Keywords where we rank in Google's top ten slipped: 71 (15 Dec), 63, 62.
- **Gemini: the one real decline.** Named 41.8% on 15 Dec, then 28.9% and 27.7%; cited 55.0%, then 46.5% and 47.8%. Questions lost (named in 5 or 6 of 6 answers over 11 and 15 Dec, 0 or 1 over 19 and 23 Dec): best AI tool for GSTR 2B reconciliation, best GSTR 2B reconciliation software, how to automate purchase entry in tally prime, how to use AI in tally prime, best AI accounting software for startups. Gained: best AI accounting software in india, dashboard software for tally data, free AI tools for chartered accountants (2 of 6 to 6 of 6 each).
- **ChatGPT wins (0 or 1 of 6 to 5 or 6 of 6):** best suvit alternatives, any AI tool for bank statement to tally entries, vyapar taxone alternatives, the team-of-5 vendor bills question (S007), Tally tools without the Tally password (D009). Lost: free AI tools for chartered accountants (5 to 0), CA firm bank statement conversion (S010, 3 to 0).
- **Visits from assistants (GA4, human only):** week of 7 Dec 46, week of 14 Dec 59, 21 to 22 Dec 21. No key events from these visits.
- **Timing again:** the 23 Dec run finished at 08:01 IST, after the 07:53 recommendations refresh, so tasks are still built on an older run.

## 23 Dec 2026: why organic MQLs fell from 101 (week 2) to 64 (week 3)

Owner asked whether it is the holidays. HubSpot deals with Deal Source "AiA-Organic", split by the deal's Original Traffic Source; counts only.

| Original traffic source | Week 1 | Week 2 | Week 3 |
|---|---|---|---|
| Offline (created by an integration) | 27 | 30 | 14 |
| Organic social | 10 | 17 | 4 |
| Organic search | 25 | 14 | 18 |
| Direct | 9 | 15 | 9 |
| Referrals | 17 | 13 | 11 |
| Paid social | 4 | 9 | 5 |
| Other campaigns | 1 | 2 | 3 |
| AI referrals | 2 | 1 | 0 |

- **Not the holidays, as far as search shows:** Google search leads rose (14 to 18) and branded search clicks were flat (437 to 446 a week, `aeo_gsc_brand_daily`). Week 3 ended on 20 Dec, before Christmas week.
- **Organic social, -13:** all Instagram (17 to 2). Week 2 was the outlier (9 in week 1), with 6 on 7 Dec alone.
- **Offline, -16:** nearly all deals made by the "revhero - aia updated workflow" integration (27, 27, 12). A step down from about 13 Dec: roughly 4 a day in week 2, 2 a day in week 3. The same integration made only 14 and 24 deals in all on 13 and 14 Dec (the 14 Dec outage), about 85 a day otherwise. From 13 Dec, deals with no Deal Source also fell from 12 to 23 a day to about 3, which points to a change in how that workflow tags or routes leads around then (the 16 Dec routing change sends some offline leads to self-onboarding). Not verified.
- **Direct, -6:** not explained.

## 24 Dec 2026: outreach tasks the owner can close by hand (outreach automation paused)

- Checked the three open Domain Rating 50+ replies against their live pages (no changes made):
  - **tools.launchllama.co (75, task O-17fc0b03):** the page we asked to join, "The 6 Best AI Bookkeeping Software in 2026", no longer exists. It now redirects to the site's "Financial planning" category page, a community-upvoted list of unrelated consumer tools. Tom Otto's "Yes let's do it" (17 Dec) has had no answer from us. The site sells featured listings, so what he agreed to is likely a paid directory listing, not the cited article.
  - **outrightcrm.com (60, O-f14ff2a1):** page live, still leaves us out. He asked on 30 Nov for an email to the sales address; no email is recorded as sent.
  - **startupstash.com (66, O-d1d14093):** page live, still leaves us out. Reply of 17 Dec quotes $2,000 for review and inclusion.
- techstory.in (72, O-01ff55c6) is listed; payment and the permanence confirmation are still not recorded.
- Below the Domain Rating 50 rule and not proposed for today: thefuturismtoday.com (29, ₹8,500 for the #1 spot), finodeal.com (1.5, agreed to a link exchange), startupadvisory.in (2, "Sure"), the-ai-future.com (14, emailed 11 Dec, no reply). rankite.com stays with the owner.

## 24 Dec 2026: "tally ira alternative" on Google, two of our pages shown (owner's screenshot)

- Owner's Google screenshot for "tally ira alternative": the AI Overview cites `/blog/is-suvit-good-for-tally-automation` in its side panel, and `/vs/tally-ira` is the first organic result under it. Owner calls it a clear AEO win.
- **`/blog/is-suvit-good-for-tally-automation`** (task W-C009, Webflow agent): created in Webflow 30 Nov 2026, 08:21 IST, first live 30 Nov, 18:48 IST; edited 3 Dec 12:44 IST (the date Google shows); last published 7 Dec 15:08 IST.
- **`/vs/tally-ira`** ("TallyIra Alternative for Tally: AI Accountant Compared"): a static page made by the team before this programme, created 18 Aug 2026, last edited 28 Sep 2026. The programme's part: the Webflow agent added links to it from three blog posts on 16 Dec (task W-RANK-b97b6588: tally-on-mobile, how-do-i-automate-bank-statement-entries-in-tally-prime, tally-integration-with-ai-accountant).
- **Side effect to fix:** the same AI Overview repeats "₹7,000/year plus GST (list ₹14,000)" for Vyapar TaxOne, citing AI Accountant. That is the figure from our posts that can no longer be confirmed (22 Dec entry). It appears in this post's body, table, FAQ and FAQ schema too.

## 24 Dec 2026: listings the owner can do himself (no outreach needed)

- **Review sites (8 "Listing" tasks):** Capterra (High), SoftwareSuggest (High), Technology Counter (High), G2, GetApp, SourceForge, Slashdot (Medium), Gartner Peer Insights (Low).
- **Already listed (web search, 24 Dec):** AI Accountant has profiles on Capterra, GetApp and Software Advice, with a handful of reviews (counts differ by country page, 1 to 19). Their description says it integrates with "Tally and Zoho Books"; the facts file says Tally only, so the profile text needs correcting. No profile was found on G2, SoftwareSuggest, Technology Counter, SourceForge or Slashdot (not exhaustive).
- **Directories with a submit form (outreach tasks):** comparebiztech.com (15, O-03742b89), 100xfounder.com (22, O-88ba9ed8), aiwizard.ai (no rating, O-a0e19373). Below the Domain Rating 50 rule; low value.
- Not checked: whether any of these charge for a basic listing.

## 26 Dec 2026: decision to build a standalone AEO snapshot app for other companies

- **Owner's decision:** build a simple standalone app, separate from this repository and from any Claude session: enter a company's website, review drafted buyer questions, and get a report on where it stands in ChatGPT, Gemini, Perplexity and Google AI Overviews and which gaps to work on.
- **Shape agreed:** Next.js on Vercel in its own private repository; a new Supabase project so client audits stay apart from AI Accountant's data; a once-a-minute scheduler in Supabase drives the capture queue (no n8n); one capture-service key and one AI model key, added by the owner in Vercel and Supabase settings; password-protected; a monthly spending cap in the app.
- **Estimate:** about 3 to 4 days to build; under $1 per audit for captures, to be confirmed on the first test audit.
- **Open:** this session has no access to the owner's Vercel team, so deployment needs the owner's one-time approval or an import of the repository into Vercel. Which capture service (the dashboard's, if it can have its own key, or the official APIs) is still to be settled.
- Not to be stored in this public repository: client names, audit results, keys.

## 26 Dec 2026: AEO Snapshot app built (private repository, not deployed yet)

- **What:** the standalone audit app from the decision above, in the private repository `aeo-snapshot` (pushed to its `main`). Enter a website; it reads the site and runs site checks, drafts brand, competitors, about 40 buyer questions and 20 Google searches with Claude, lets the user edit them, captures answers from ChatGPT, Gemini, Perplexity and Google AI Overviews through treg (same endpoints as the dashboard's n8n workflow), and builds a report: named and linked rates with likely ranges, share of voice, per-question winners, most-cited outside pages checked for the brand name, own pages cited, Google searches, site checks and a top-10 action plan. PDF via the browser and a read-only share link.
- **Stack:** Next.js 16 on Vercel, a new Supabase project (schema `snap`), a once-a-minute Supabase scheduler calling the app's worker, password sign-in, `noindex` everywhere, a monthly spending cap (default $25).
- **Tested here:** build passes; a full audit ran end to end on a local database with a fake capture service (captures, ChatGPT task polling, retries, scoring, gaps, rule-based plan), including the click path Run → progress → report in the browser; the website reader was tested on aiaccountant.com. One test hit the real capture service with a dummy key by mistake: every call was refused as an invalid token, so nothing was charged. That test exposed a flaw (a refused key used up all attempts in seconds), now fixed: a refused key or no balance pauses captures and shows a note.
- **Not tested:** real Claude calls and real captures (no keys in this session; paid), and deployment (this session has no access to the owner's Vercel team).
- **Cost estimate:** about $0.67 per default audit for captures, from the dashboard's per-call rates; to confirm on the first real audit.
