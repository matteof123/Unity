---
status: draft
owner: matteo@kinetyca.com
last_updated: 2026-06-25
skill: o3-1-icp-list-spec
---

# List-Build Spec — M&M (wave 1)

> **Reconciliation note:** a list already exists — **~1,930 companies / ~2,019 people**, deduped, tagged IAG vs TA, built via Discolike + Clay + Lusha and verified against the Revi.ai source lists. `[sourced: Slack/ClickUp/Gmail]` This spec **documents and tightens** that build; it does not restart it. Beyond-Ohio expansion can run through `o3-2-build-leads` using the neutral filters below.

## Segment 1 — T&A Add-Ons (wave-1 priority; "double down")

**Company filters**
- Industry/keywords: CPA firm, tax, accounting, assurance, attest, audit, advisory; specialty tax (SALT, cost segregation, R&D credits), business valuation.
- Size: **headcount 5–100** + **revenue floor ~$2M** (strip micro/solo); EBITDA $1–5M where known.
- Ownership: PE-backed, VC-backed, founder-owned.
- Geo: **Ohio (wave 1)** → Midwest Tier-2 → all-US.
- **Exclude:** law/legal services, civil litigation, pure financial services, fiduciary/guardianship, cannabis & real-estate-niche CPAs, narrow government-audit, equipment appraisal, bookkeeping-only / retail tax-prep < ~$2M.
- **Look-alike seeds:** Holbrook & Manter, Ciuni & Panichi, Flagel Huber Flagel, Kentner Sellers, Premier Tax CPAs, Skoda Minotti.

**Person filters**
- Titles: CEO, President, Owner, CFO, Founder, Co-Founder, Managing Partner, Partner.
- Exclude: Executive Assistant to CEO/CFO.
- **1–3 contacts/company** (decision-maker + one backup). Never every partner.

## Segment 2 — IAG Add-Ons ("expand")

**Company filters**
- Industry/keywords: forensic accounting, investigative accounting, IAG, litigation support, fraud/forensic, insurance claims accounting.
- Defining trait: **serves insurance companies in the claims process.**
- Size: **headcount 5–150**; ownership same.
- Geo: **US (national)** — pool is thin, don't Ohio-restrict.
- **Exclude:** forensic *engineering* / accident reconstruction (that's a Tier-2 adjacency — separate list), equipment appraisal (e.g., Irontrax).
- **Look-alike seeds:** the Dec-2025 Revi "IAG add-ons" companies list; StoneTurn (adjacency reference only).

**Person filters**
- Titles: above + Lead/Principal Forensic Partner. 1–3 contacts/company.

## Suppression (mandatory — cold hits net-new only)
- The **~1,000–1,500 already-contacted** universe + the **~20 paused conversations** — export from M&M HubSpot (access granted 06-24). `[sourced]`
- Current M&M clients/subsidiaries.
- **Anyone warm or AGN-connected → route to the referral/warm-intro track, NOT cold.** Warm relationships are the #1 signal; do not burn them with a cold sequence.

## Per-lead opener spec
- Grounded opener prompt (framework standard): one sentence, ≤20 words, a specific true fact about the firm (a service they refer out, a leadership change, an IPA mention, an award), bridged to the succession/referral tension. Facts from source only; no "I saw / I came across / congrats"; no em dashes; **observed, not scored.**
- **Role-level fallback** for FALLBACK returns; the segment premise carries relevance when the opener is empty.
- **Hallucination QA:** sample 20 rendered openers/batch; every claim must be in the source. (Heightened risk here — generic shared company names pull wrong-firm data.)

## Volume ramp (precision, not volume)
- 15 emails/day/inbox warming → **30/day max.** Tiered cadence (T1/T2/T3 per strategy brief). Multi-year drip with periodic pressure-pauses. **Not** the brain's ~20k/month.

## Handoff to o3-2-build-leads
Translate each segment to neutral `DiscoveryFilters` (titles, seniorities, geoCountries, industries, companySizes, keywords, excludeTitles, companyNames=seeds) for the beyond-Ohio expansion. `o3-2` owns the preview/cost gate, waterfall, dedup, verification, Supabase write. **Caveat:** the current build used Discolike/Clay/Lusha (not the standard owned→Blitz→AI-Ark→Prospeo waterfall) — reconcile dedup against Supabase `contacts` before any new spend.
