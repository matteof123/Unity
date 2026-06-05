# Unity Partners — Client Brain

Single source of truth for the Unity Partners + Meaden & Moore (M&M) outbound engagement.

## What's in here

| File | What it is |
|------|------------|
| `Unity_GTM_Playbook_2026-06-04.pdf` | The definitive Go-To-Market playbook covering Unity's PE-firm-level positioning + M&M's M&A-target outreach. The doc Kinetyca and Unity work from. |
| `generate_gtm_playbook.py` | Generator script for the PDF. Re-run to refresh after strategy calls. |
| `CLAUDE.md` | Client brain — facts, ICP, signals, ABM plays, tooling, open questions. Lives at the root for fast lookup. |
| `campaigns/` | Active and historical EmailBison campaigns + lead lists. |
| `case-studies/` | Cleared social proof (JM Green, Long Cook & Samsa, LBC International + Columbus Blue Jackets, Speedeon). |
| `call-summaries/` | Fireflies transcript notes from Friday strategy calls. |
| `client-briefs/` | Original client uploads (Drive snapshots). |
| `gtm-playbook/` | Historical playbook versions. |
| `optimization/` | Campaign performance logs + copy evolution. |

## Two-Layer Engagement

Unity Partners is a lower-middle-market PE firm. Two outbound motions run on the same Kinetyca stack:

1. **Unity-level** — sourcing founder-led service businesses (acquisition pipeline).
2. **Portfolio-level** — buy-side M&A add-on sourcing per portco.

Active portcos on Kinetyca: **M&M** (this repo), **Yardmaster** (separate repo: `matteof123/Yardmaster`), **Aqusag** (separate repo).

## Hard Constraints

- Never include `[first_name]` or any bracket placeholder in copy
- Never include "Best,", sender name, or signature text in email body variables — EmailBison's `{SENDER_EMAIL_SIGNATURE}` handles it
- 50–80 words per email, no em dashes, no exclamation marks, no spam words
- Subject lines: max 3 words, all lowercase except first letters of company/person names
- Campaigns always created PAUSED — never activate without explicit human approval
- Only use social proof names from `case-studies/` — never invent customer references

## Weekly Sync

Fridays 10am Central / 11am Eastern. Sounak Banerji, Alex Bastianello, Callie Heerwagen (Unity) + Matteo Fois, David Turewicz (Kinetyca).
