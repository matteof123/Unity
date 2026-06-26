---
status: draft
owner: matteo@kinetyca.com
last_updated: 2026-06-25
skill: o1-1-client-research
sources: [Drive UVP+BD docs, Fireflies calls 05-13/05-26/05-29/06-05/06-08, Slack #unity-task-force, Gmail, ClickUp "Unity M&A", meadenmoore.com, unitypartnerslp.com]
---

# Company Brief — Meaden & Moore (M&M) buy-side M&A

> Built from a 6-source sync (Drive, Fireflies, Slack, Gmail, ClickUp, web). Every claim is `[sourced: origin]` or `(inferred)`. Proof permission is in `proof-matrix.md`.

## The one critical framing: two different "buyers"

This engagement has two buyers, and copy must never blend them. `[sourced: Drive + Fireflies, repeated]`

1. **The cold-outbound recipient = an acquisition-target firm owner** (a CPA / forensic-accounting firm M&M wants to *buy*). Their pains are in `snippets/pains.md` §A (succession, service-gaps, talent, AI). This is who the copy is written to.
2. **Kinetyca's client = Unity / M&M.** Their pains are operational (sourcing is "the hole in our process," everything in spreadsheets, no scale, operators at 100% capacity). These are what Kinetyca's *service* fixes and must **never** appear in target-facing copy. `snippets/pains.md` §B.

This is **buy-side M&A sourcing, not customer acquisition.** Sounak, 2026-05-26: *"It's not customer acquisition cost. You're not acquiring customers."* `[sourced: Fireflies 05-26]` The buyer thinks for **~5–7 years** before transacting. `[sourced: Fireflies 05-29]`

## What M&M is

100-year-old Cleveland public-accounting platform. Five practice areas `[sourced: meadenmoore.com]`: Advisory & Consulting, Audit & Assurance, **Investigative & Forensic Accounting (the "IAG" group)**, Tax, Wealth Center. ~200 specialists across 15 offices (US + London). HQ: 1375 East Ninth St, Cleveland OH.

**⚠️ Domain correction:** M&M is at **meadenmoore.com**. The brain's `m-m.com` is dead (HTTP 503). `[sourced: web]` Fix before any email link or valuation-tool embed.

**Snapshot** `[sourced: BD Assessment]`: revenue $57M → $58M LTM → $60M target. M&A history: 1 add-on last year, 0 YTD, ~2 targeted next year at ~$2M EBITDA each. Target deal $500K–$5M EBITDA, $5–30M TEV. No systematic M&A outbound to date, no dedicated BD function.

## Who runs it (reconciled — see name flag)

- **M&M side:** Jim Rollins (CEO, became CEO 2025, takes meetings), Andrew "Andy" Clark (President, IAG/Litigation), Tim Perdion (COO), Sarah K. Lynch (Partner, Assurance — brain's "Sarah L."), **Michelle Ondrey (Marketing Director — owns Apollo/HubSpot procurement)**, Bill Novak. `[sourced: web + Gmail]` CEOs take meetings only; **no dedicated BD function** `[sourced: BD Assessment]`.
- **Unity side:** Sounak Banerji (engagement lead), **Callie Blankenau (cblankenau@ — day-to-day M&A-development lead)**, Olivia Schmidt (ICP feedback + KPIs), Alex Bastianello, Zaid Elouad, Maya Rezzonico, Shonok (calendar gatekeeper), Nathan Arnold (Finance). `[sourced: web + Gmail + ClickUp]`
- **Kinetyca:** Matteo Fois (GTM strategist), Suleman Muhammad (GTM engineer; suleman@kinetyca.com / @northstargtm.co.uk), David Turewicz (sales/invoicing). `[sourced: Slack + Gmail]` (Ravi does not appear in any live source.)

**🚩 NAME FLAG (needs your one-line confirm):** the brain names "Kelly Heerwagen" as Unity lead and *separately* "Callie Heerwagen (cblankenau@)". All live sources show **one** Unity-side BD/M&A lead: **Callie Blankenau** (public title "Team Lead, Business Development"; email cblankenau@). Fireflies transcribes her as "Callie Heerwagen." She said she *"met the M&M team for the first time"* on 2026-05-29, so she is **Unity-side, not M&M-side**. Treated here as one person, **Callie Blankenau**. Confirm there is no separate "Kelly."

## Stack reality (corrected — matters for copy mechanics)

The live M&M motion runs on **Apollo (sequencing, manual send) + HubSpot (pipeline; a new instance siloed inside M&M's existing HubSpot) + Clay (enrichment) + Zapmail (3 dedicated sending domains, to protect M&M's primary domain) + OutboundSync (proposed, for KPI depth).** `[sourced: Gmail + Slack + ClickUp + Fireflies]`

**NOT EmailBison / Supabase** — those are generic Kinetyca defaults in the brain and the repo README; EmailBison was deferred pending a demo (client: *"I want to see a demo before we bite off that piece"* `[sourced: Fireflies 06-05]`). **Implication:** the EmailBison `{SENDER_EMAIL_SIGNATURE}` mechanic I cited earlier does not apply — copy uses **Apollo merge fields**, sent from **the CEO's identity** `[sourced: Fireflies 05-29]`, reviewed and sent manually (*"nothing goes out automatically"* `[sourced: Gmail + Fireflies 06-08]`).

## Commercials (corrected)

Signed 90-day pilot. Offered **$10k/mo or $28.5k upfront** (Unity M&A engine $6.5k + Yardmaster $4.5k, portco-analysis free, $1k off Unity). `[sourced: Gmail, David 05-13]` Brain's "~$11k/$33k" is the pre-discount figure. Signed + first invoice mid-May via IQ-EQ. Client intends per-portco price to **drop** after the pilot proves out; *"All I don't want is a model that scales with each portco"* (Sounak). `[sourced: Fireflies 05-13]` Most portcos have ~$0 marketing budget — keep scope lean.

## Open gaps (carried into proof-matrix + qualification gate)

1. Year-1 quantified outcomes for JM Green / Long Cook & Samsa / LBC International — **still open** (not in any source). `[sourced: absence across all 6]`
2. Cleared insurance-carrier names (IAG angle) — open.
3. Named M&M AI tooling (AI angle) — open; **and M&M has no public AI story** (external narrative = "data analytics / technology-enabled advisory") `[sourced: web]`.
4. Current numeric IPA rank — only "Best of the Best" (3x) found publicly, no Top-125/500 number. `[sourced: web]`
5. ~20-person paused-conversation list + the ~1,000–1,500 already-contacted universe — in HubSpot/Jim & Andy's heads; HubSpot access granted 06-24, now exportable. `[sourced: Gmail + Fireflies]`
6. **No recorded target-seller VoC.** All seller pains/objections are M&M's *hand-written hypothesis* (UVP doc), not transcripts of actual sellers. `(inferred from absence)`
