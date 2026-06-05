"""
Unity Partners GTM Playbook generator.

This builds a single PDF that covers two layers:
  1. Unity Partners (the PE firm itself) — its UVP, thematic verticals, and the
     buy-side outreach machine that lands founder-led service businesses.
  2. Meaden & Moore (M&M) — Unity's first activated portfolio company, doing
     M&A add-on sourcing through Kinetyca infrastructure.

Both run on the same Kinetyca outbound stack, so they live in one playbook.

Sources synthesized:
  - Business Dev Assessment - [Meaden & Moore].xlsx (Drive, 1. Analysis)
  - UVP and Offer - [Unity].docx (Drive, 1. Analysis)
  - Copy of UVP and Offer - [Meaden and Moore].docx (Drive, 1. Analysis)
  - Fireflies: Onboarding | Unity Partners <> Kinetyca (2026-05-29)
  - Fireflies: Onboarding | Unity Partners <> Kinetyca (2026-05-26)
  - Fireflies: Unity x Kinetyca (2026-05-13)
"""

from datetime import datetime
from pathlib import Path

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_JUSTIFY
from reportlab.lib.pagesizes import LETTER
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import inch
from reportlab.platypus import (
    BaseDocTemplate,
    Frame,
    PageBreak,
    PageTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle,
)

# ---- design tokens ----------------------------------------------------------

UNITY_NAVY = colors.HexColor("#0B2545")
UNITY_TEAL = colors.HexColor("#13A3A3")
UNITY_GREY = colors.HexColor("#4A5568")
LIGHT_GREY = colors.HexColor("#F4F5F7")
ACCENT = colors.HexColor("#D97757")

PAGE_W, PAGE_H = LETTER
MARGIN = 0.9 * inch
USABLE_W = PAGE_W - 2 * MARGIN  # 6.7"

OUTPUT = Path(__file__).parent / "Unity_GTM_Playbook_2026-06-04.pdf"


# ---- styles -----------------------------------------------------------------

ss = getSampleStyleSheet()

H_TITLE = ParagraphStyle(
    "TitleBig", parent=ss["Title"], fontName="Helvetica-Bold",
    fontSize=34, leading=40, alignment=TA_CENTER, textColor=UNITY_NAVY,
)
H_SUB = ParagraphStyle(
    "SubTitle", parent=ss["Title"], fontName="Helvetica",
    fontSize=15, leading=20, alignment=TA_CENTER, textColor=UNITY_GREY,
)
H1 = ParagraphStyle(
    "H1", parent=ss["Heading1"], fontName="Helvetica-Bold",
    fontSize=20, leading=26, textColor=UNITY_NAVY, spaceBefore=8, spaceAfter=10,
)
H2 = ParagraphStyle(
    "H2", parent=ss["Heading2"], fontName="Helvetica-Bold",
    fontSize=14, leading=18, textColor=UNITY_TEAL, spaceBefore=12, spaceAfter=6,
)
H3 = ParagraphStyle(
    "H3", parent=ss["Heading3"], fontName="Helvetica-Bold",
    fontSize=11, leading=14, textColor=UNITY_NAVY, spaceBefore=8, spaceAfter=4,
)
BODY = ParagraphStyle(
    "Body", parent=ss["BodyText"], fontName="Helvetica",
    fontSize=10, leading=14, textColor=colors.HexColor("#1A202C"),
    spaceBefore=2, spaceAfter=6, alignment=TA_JUSTIFY,
)
BODY_TIGHT = ParagraphStyle(
    "BodyTight", parent=BODY, spaceBefore=0, spaceAfter=2,
)
BULLET = ParagraphStyle(
    "Bullet", parent=BODY, leftIndent=14, bulletIndent=4,
    spaceBefore=1, spaceAfter=2, alignment=TA_LEFT,
)
TABLE_CELL = ParagraphStyle(
    "TableCell", parent=BODY, fontSize=9, leading=12,
    spaceBefore=0, spaceAfter=0, alignment=TA_LEFT,
)
TABLE_HEADER = ParagraphStyle(
    "TableHeader", parent=TABLE_CELL, fontName="Helvetica-Bold",
    textColor=colors.white, alignment=TA_LEFT,
)
CALLOUT = ParagraphStyle(
    "Callout", parent=BODY, fontName="Helvetica-Oblique",
    textColor=UNITY_GREY, spaceBefore=4, spaceAfter=8, alignment=TA_LEFT,
)
TOC_ITEM = ParagraphStyle(
    "TocItem", parent=BODY, fontSize=11, leading=18,
    spaceBefore=2, spaceAfter=2, alignment=TA_LEFT,
)


def p(text, style=BODY):
    return Paragraph(text, style)


def bullets(items, style=BULLET):
    return [Paragraph(f"&bull;&nbsp; {it}", style) for it in items]


def callout_box(text):
    tbl = Table(
        [[Paragraph(text, CALLOUT)]],
        colWidths=[USABLE_W],
    )
    tbl.setStyle(
        TableStyle([
            ("BACKGROUND", (0, 0), (-1, -1), LIGHT_GREY),
            ("BOX", (0, 0), (-1, -1), 0.5, UNITY_TEAL),
            ("LEFTPADDING", (0, 0), (-1, -1), 10),
            ("RIGHTPADDING", (0, 0), (-1, -1), 10),
            ("TOPPADDING", (0, 0), (-1, -1), 8),
            ("BOTTOMPADDING", (0, 0), (-1, -1), 8),
        ])
    )
    return tbl


def styled_table(data, col_widths, header_row=True):
    """data is a 2D array of strings; wraps each cell in a Paragraph."""
    wrapped = []
    for r_idx, row in enumerate(data):
        style = TABLE_HEADER if header_row and r_idx == 0 else TABLE_CELL
        wrapped.append([Paragraph(str(cell), style) for cell in row])
    tbl = Table(wrapped, colWidths=col_widths, repeatRows=1 if header_row else 0)
    style = [
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("GRID", (0, 0), (-1, -1), 0.4, colors.HexColor("#D1D5DB")),
        ("LEFTPADDING", (0, 0), (-1, -1), 6),
        ("RIGHTPADDING", (0, 0), (-1, -1), 6),
        ("TOPPADDING", (0, 0), (-1, -1), 6),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 6),
    ]
    if header_row:
        style.append(("BACKGROUND", (0, 0), (-1, 0), UNITY_NAVY))
    # zebra
    for i in range(1 if header_row else 0, len(data)):
        if i % 2 == (1 if header_row else 0):
            style.append(("BACKGROUND", (0, i), (-1, i), LIGHT_GREY))
    tbl.setStyle(TableStyle(style))
    return tbl


# ---- page templates ---------------------------------------------------------

def cover_page(canvas, doc):
    canvas.saveState()
    canvas.setFillColor(UNITY_NAVY)
    canvas.rect(0, 0, PAGE_W, PAGE_H, fill=1, stroke=0)
    canvas.setFillColor(UNITY_TEAL)
    canvas.rect(0, PAGE_H - 1.2 * inch, PAGE_W, 0.15 * inch, fill=1, stroke=0)
    canvas.rect(0, 1.0 * inch, PAGE_W, 0.15 * inch, fill=1, stroke=0)
    canvas.setFillColor(colors.white)
    canvas.setFont("Helvetica", 11)
    canvas.drawCentredString(PAGE_W / 2, PAGE_H - 0.7 * inch, "KINETYCA  •  GO-TO-MARKET PLAYBOOK")
    canvas.drawCentredString(PAGE_W / 2, 0.6 * inch, "CONFIDENTIAL — INTERNAL USE ONLY")
    canvas.restoreState()


def normal_page(canvas, doc):
    canvas.saveState()
    canvas.setFillColor(UNITY_NAVY)
    canvas.rect(0, PAGE_H - 0.5 * inch, PAGE_W, 0.5 * inch, fill=1, stroke=0)
    canvas.setFillColor(colors.white)
    canvas.setFont("Helvetica-Bold", 10)
    canvas.drawString(MARGIN, PAGE_H - 0.32 * inch, "UNITY PARTNERS")
    canvas.setFont("Helvetica", 9)
    canvas.drawRightString(PAGE_W - MARGIN, PAGE_H - 0.32 * inch, "GTM Playbook  •  2026-06-04")
    canvas.setFillColor(UNITY_GREY)
    canvas.setFont("Helvetica", 9)
    canvas.drawRightString(PAGE_W - MARGIN, 0.5 * inch, f"Page {doc.page}")
    canvas.drawString(MARGIN, 0.5 * inch, "Kinetyca  •  matteo@kinetyca.com")
    canvas.restoreState()


def build():
    doc = BaseDocTemplate(
        str(OUTPUT),
        pagesize=LETTER,
        leftMargin=MARGIN,
        rightMargin=MARGIN,
        topMargin=0.8 * inch,
        bottomMargin=0.8 * inch,
        title="Unity Partners — GTM Playbook",
        author="Kinetyca",
    )

    cover_frame = Frame(MARGIN, MARGIN, USABLE_W, PAGE_H - 2 * MARGIN, id="cover")
    main_frame = Frame(MARGIN, MARGIN, USABLE_W, PAGE_H - 2 * MARGIN, id="main")

    doc.addPageTemplates([
        PageTemplate(id="cover", frames=[cover_frame], onPage=cover_page),
        PageTemplate(id="main", frames=[main_frame], onPage=normal_page),
    ])

    story = []
    story.extend(build_cover())
    story.append(PageBreak())
    story.extend(build_toc())
    story.append(PageBreak())
    story.extend(build_section_1())
    story.append(PageBreak())
    story.extend(build_section_2())
    story.append(PageBreak())
    story.extend(build_section_3())
    story.append(PageBreak())
    story.extend(build_section_4())
    story.append(PageBreak())
    story.extend(build_section_5())
    story.append(PageBreak())
    story.extend(build_section_6())
    story.append(PageBreak())
    story.extend(build_section_7())
    story.append(PageBreak())
    story.extend(build_section_7b())
    story.append(PageBreak())
    story.extend(build_section_8())
    story.append(PageBreak())
    story.extend(build_section_9())
    story.append(PageBreak())
    story.extend(build_appendix())

    doc.build(story)
    print(f"Wrote {OUTPUT}")


# ---- sections ---------------------------------------------------------------

def build_cover():
    cover_style = ParagraphStyle(
        "CoverTitle", fontName="Helvetica-Bold", fontSize=44,
        leading=52, alignment=TA_CENTER, textColor=colors.white,
    )
    sub_style = ParagraphStyle(
        "CoverSub", fontName="Helvetica", fontSize=18, leading=24,
        alignment=TA_CENTER, textColor=UNITY_TEAL,
    )
    company_style = ParagraphStyle(
        "Company", fontName="Helvetica-Bold", fontSize=38, leading=46,
        alignment=TA_CENTER, textColor=colors.white,
    )
    date_style = ParagraphStyle(
        "Date", fontName="Helvetica", fontSize=12, leading=16,
        alignment=TA_CENTER, textColor=UNITY_TEAL,
    )
    return [
        Spacer(1, 1.6 * inch),
        Paragraph("Go-To-Market", cover_style),
        Paragraph("Playbook", cover_style),
        Spacer(1, 0.4 * inch),
        Paragraph("Unity Partners", company_style),
        Spacer(1, 0.1 * inch),
        Paragraph("&amp; the Meaden &amp; Moore M&amp;A engine", sub_style),
        Spacer(1, 1.2 * inch),
        Paragraph("Generated 2026-06-04 by Kinetyca", date_style),
        Spacer(1, 0.4 * inch),
        Paragraph("v1.0  •  Source of truth for outbound copy &amp; targeting", date_style),
    ]


def build_toc():
    sections = [
        ("01", "Client Overview", "Unity Partners + the M&amp;M activation"),
        ("02", "UVP &amp; Positioning", "What Unity sells, what M&amp;M sells"),
        ("03", "Social Proof &amp; Case Studies", "Portfolio + completed integrations"),
        ("04", "Target Verticals", "7 M&amp;M target categories + Unity's 4 themes"),
        ("05", "Ideal Customer Profiles", "Personas by vertical"),
        ("06", "Pain-to-Value Mapping", "Where the messaging lives"),
        ("07", "Signals, Triggers &amp; Timing", "Revealed-preference, not vanity signals"),
        ("07b", "Workflow &amp; Cold-Call Orchestration", "CRM architecture, per-portco channel mix, the call-volume reality"),
        ("08", "Cold Email Messaging Angles", "Hooks, leads, proof, subject lines"),
        ("09", "AI-Identified Opportunities", "Hypotheses not yet validated by the client"),
        ("A", "Appendix", "Data sources, commercials &amp; open questions"),
    ]
    out = [
        Spacer(1, 0.3 * inch),
        Paragraph("Table of Contents", H1),
        Spacer(1, 0.2 * inch),
    ]
    rows = [["Section", "Title", "What's inside"]]
    for num, title, desc in sections:
        rows.append([num, title, desc])
    out.append(styled_table(rows, col_widths=[0.7 * inch, 2.2 * inch, USABLE_W - 2.9 * inch]))
    out.append(Spacer(1, 0.3 * inch))
    out.append(callout_box(
        "<b>How to read this:</b> Section 1 sets the two-layer context — Unity Partners "
        "is the PE firm, Meaden &amp; Moore is the first portfolio company we activated. "
        "Sections 2–8 are written for the M&amp;M campaign because that's the active use case. "
        "Section 9 flags AI-surfaced angles the client has not yet validated; treat as "
        "hypotheses, not strategy."
    ))
    return out


def build_section_1():
    out = [
        Paragraph("01 &nbsp; Client Overview", H1),
        Paragraph("Two motions, one outbound stack — and a terminology trap", H2),
        p(
            "When Unity says 'Unity work' they mean <b>two distinct motions</b>. The first is "
            "<b>theme work</b> — sourcing for <i>new</i> platform companies in Unity's thematic "
            "verticals (pool services, tax &amp; accounting, plumbing &amp; HVAC, legal services). "
            "No company exists yet for those — Unity is building a platform by buying a first "
            "business. The second is <b>portco M&amp;A</b> — add-on sourcing for <i>existing</i> "
            "portfolio companies. Meaden &amp; Moore (M&amp;M) is the first activated portco. "
            "Yardmaster and Aqusag are also Unity portcos but on separate Kinetyca lanes for "
            "their own go-to-market sales, NOT for M&amp;A."
        ),
        p(
            "M&amp;M (portco M&amp;A) is the live use case driving this playbook. The lists, "
            "copy, signals, channels and offers below are written for M&amp;M's M&amp;A targets — "
            "small CPA, specialty tax, forensic accounting, actuarial, litigation support, "
            "dispute resolution and forensic engineering firms across the Midwest. The Unity-"
            "level framing in Section 2 carries forward to every future activation (both new "
            "portco M&amp;A engines and the first theme-work platform build)."
        ),
        callout_box(
            "<b>The bigger channel that isn't outbound:</b> Kelly Heerwagen was explicit on "
            "the 2026-05-26 call that the <b>largest</b> portion of her job is intermediary "
            "coverage — touching as many investment banks and M&amp;A brokers as possible. "
            "That channel produces most of M&amp;M's deal flow today. Direct M&amp;A outbound "
            "is roughly 1/3 of her time. Kinetyca's job is to systematize that 1/3 — not "
            "replace the intermediary channel. Frame the work accordingly."
        ),
        Spacer(1, 0.1 * inch),
        Paragraph("Unity Partners — the firm", H2),
        p(
            "Unity Partners is a thematic, operator-led private equity firm built on a single "
            "premise: PE firms at this market cap usually have a deal team and maybe a part-time "
            "operating partner. Unity has six structured Propel practice areas — talent, "
            "technology, sales &amp; marketing, capital &amp; connecting, finance &amp; operations, "
            "and governance &amp; security — that engage from day one. The investors and the "
            "operators are the same team."
        ),
        p("<b>Key facts:</b>", BODY_TIGHT),
        *bullets([
            "Tagline: <i>Build Better Together</i>",
            "Stage: lower-middle-market PE (LMM)",
            "Sweet spot deal: $500K–$5M in EBITDA, $5–30M TEV",
            "Sales cycle: ~2+ years from first touch to LOI; up to 7 years from awareness to transaction",
            "Geography: US, Midwest priority (Tier 2 cities)",
            "Structure: employee ownership plans on exit — abundance framing",
            "Verticals: pool services, tax &amp; accounting, plumbing &amp; HVAC, legal services (plus thematic adjacencies)",
        ]),
        Spacer(1, 0.1 * inch),
        Paragraph("Meaden &amp; Moore — first portfolio activation", H2),
        p(
            "Meaden &amp; Moore is a 100-year-old Cleveland-based public accounting platform "
            "with national scope across tax, audit, forensic (IAG), advisory and wealth "
            "management. They have done one add-on in the last twelve months and need a "
            "repeatable, multi-touch buy-side engine — they have never run systematic M&amp;A "
            "outbound and have no dedicated BD function."
        ),
        p("<b>M&amp;M snapshot:</b>", BODY_TIGHT),
        *bullets([
            "Revenue last year: $57M  •  LTM: $58M  •  Next-year target: $60M",
            "M&amp;A history: 1 add-on last year, 0 closed YTD, target ~2 acquisitions at ~$2M EBITDA each next year",
            "Completed integrations: JM Green, Long Cook &amp; Samsa, LBC International",
            "Client culture testimonials (top of website): Columbus Blue Jackets, Speedeon",
            "M&amp;A leads (CEOs): Jim Rollins, Andy Clark  •  Potential support callers: Sarah L., Rob H.",
            "Unity-side BD support: Alex Dieste, Olivia Schmidt, Zaid",
            "Unity BD function: <b>2 people total</b> (Kelly Heerwagen + Olivia Schmidt), expanding 300% YoY",
            "<b>CRM architecture:</b> DealCloud for actionable pipeline (PE-built, weak API); HubSpot for outbound (M&amp;A env siloed from sales-go-to-market env per portco)",
            "Sales tools (historical): Apollo, Concert (parallel dialing), Sales Handy",
            "Outbound channels: email + LinkedIn + cold calling + conferences; physical mailers reserved for tier-1",
            "<b>Total target universe:</b> ~1,500 contacts active phase, ~5,000 lifetime max per portco (Kelly, 2026-05-26)",
        ]),
        Spacer(1, 0.08 * inch),
        callout_box(
            "<b>Why this matters for copy:</b> the buyer is a founder/partner at a "
            "small services firm who will think about selling for <b>5–7 years</b> before "
            "they transact. Cold outreach is not a one-shot — it is the start of a long "
            "warming process. Every touch has to earn the next touch."
        ),
    ]
    return out


def build_section_2():
    return [
        Paragraph("02 &nbsp; UVP &amp; Positioning", H1),
        Paragraph("Unity Partners — what Unity sells founder-CEOs", H2),
        p(
            "<b>Short:</b> Unity Partners combines investment capital with a hands-on Propel "
            "team across talent, technology, sales, finance and M&amp;A — purpose-built to "
            "accelerate founder-led businesses in fragmented service markets."
        ),
        p(
            "<b>Plain English:</b> Most PE firms show up for board meetings. Unity shows up "
            "for the work. Founders get operators, not just investors; a real path to scale "
            "they couldn't access alone; and a liquidity event that doesn't end the story."
        ),
        Paragraph("Three Unity differentiators (use in this order)", H3),
        *bullets([
            "<b>Propel is real and embedded, not a slide deck.</b> Six structured practice areas with people doing the work — not generalist board-level advice. Differentiator vs. Alpine / Trivest / Percheron / Trinity Hunt.",
            "<b>Thematic conviction, not opportunistic deal flow.</b> Unity picks a small number of markets and goes deep — they understand your competitive dynamics, talent market, and tech stack before the first call.",
            "<b>The investors and the operators are the same team.</b> The standard PE model splits underwriting from execution. Unity collapses that. The CEO calls of Unity's portfolio companies are the evidence.",
        ]),
        Spacer(1, 0.1 * inch),
        Paragraph("Meaden &amp; Moore — what M&amp;M sells acquisition targets", H2),
        p(
            "<b>Short:</b> Join a 100-year-old platform that gives your clients better "
            "services, your team better careers, and you a real exit — without losing the "
            "culture you built. <i>Just getting started.</i>"
        ),
        p(
            "<b>Long:</b> Meaden &amp; Moore offers smaller firm owners a proven integration "
            "model, national scale and resources, and a culture that preserves what makes "
            "boutique firms great — so partners can accelerate their client work, reduce "
            "back-office burden, and plan a true succession."
        ),
        Paragraph("Four M&amp;M differentiators (the ones acquirees actually care about)", H3),
        *bullets([
            "<b>Instant platform expansion.</b> Forensic, international tax, transaction advisory, wealth management, ESOP, R&amp;D credits — services most target firms refer out today. Joining M&amp;M turns those leaks into revenue.",
            "<b>Built-in succession.</b> M&amp;M solves the hardest problem for small-firm owners: what happens when you're ready to step back. Real path, financially and operationally.",
            "<b>Resources without losing independence.</b> Back-office infrastructure, technology, compliance support, national brand — without the cultural destruction of being absorbed by a Big 4 or a PE-backed consolidator.",
            "<b>A partner in navigating AI — not a threat from it.</b> M&amp;M is actively building AI capability into their practice. Acquired firms get tools, training and a roadmap most small firms could never afford to develop independently. The client identified this as <i>the</i> biggest benefit.",
        ]),
        Spacer(1, 0.1 * inch),
        Paragraph("How Unity positions M&amp;M vs. the consolidators", H2),
        p(
            "M&amp;M's market is being aggressively rolled up. The honest competitive set is:"
        ),
        *bullets([
            "<b>PE-backed consolidators:</b> Citrin Cooperman, Aprio, Forvis (buying revenue multiples, rationalizing costs)",
            "<b>Strategic mid-Midwest acquirers:</b> Plante Moran",
            "<b>Independent continuation:</b> the most common 'competitor' — staying solo and slowly winding down",
        ]),
        p(
            "M&amp;M's wedge against the consolidators is 100 years of client relationship "
            "equity, NPS discipline, long-tenure testimonials, and active AI investment. "
            "Newly assembled roll-ups can't replicate any of those."
        ),
    ]


def build_section_3():
    return [
        Paragraph("03 &nbsp; Social Proof &amp; Case Studies", H1),
        Paragraph("Unity Partners proof points", H2),
        p(
            "Unity's strongest proof is its portfolio — actual operating businesses where the "
            "Propel team has shown up. The asset for cold email is the <b>operator-to-operator "
            "peer call</b>: any prospect can talk to a current or former Unity portfolio "
            "company CEO with no Unity staff on the call. Reference companies include "
            "Yardmaster (Painesville, OH), Aqusag, Capsum, Tropolis, Amplio, Bing, Big Lakes "
            "Lawncare, and Meaden &amp; Moore. Names are usable in copy as illustrative "
            "evidence of Unity's thematic conviction (commercial landscaping, public "
            "accounting, etc.)."
        ),
        Spacer(1, 0.1 * inch),
        Paragraph("Meaden &amp; Moore proof points", H2),
        p(
            "M&amp;M has three completed firm integrations on the books. These are the only "
            "names cleared for use in outbound copy as integration proof:"
        ),
        *bullets([
            "<b>JM Green</b> — completed integration",
            "<b>Long Cook &amp; Samsa</b> — completed integration",
            "<b>LBC International</b> — completed integration",
        ]),
        p(
            "Two named client testimonials live on the M&amp;M website and are usable as "
            "<b>client culture</b> proof (not M&amp;A proof):"
        ),
        *bullets([
            "<b>Columbus Blue Jockets</b> — long-tenure client testimonial",
            "<b>Speedeon</b> — long-tenure client testimonial",
        ]),
        Spacer(1, 0.1 * inch),
        Paragraph("Before / After framing", H3),
        callout_box(
            "<b>Before:</b> Firm owners delivering competent but generalist service, losing "
            "complex clients to larger platforms and struggling to retain the talent needed "
            "to keep up.<br/><br/>"
            "<b>After:</b> Their clients get specialized, tenured teams with the depth of a "
            "top-125 firm — and the firm owner gets a platform that actually supports the "
            "level of work their clients need."
        ),
        Spacer(1, 0.1 * inch),
        Paragraph("Recognition assets to lean on", H3),
        *bullets([
            "M&amp;M Glassdoor rating: 4.0  •  Top Workplaces recognition (Best Places to Work)",
            "100+ years of operating history — concrete, undisputable claim",
            "IPA Top-125 firm placement (verify exact rank before quoting in copy)",
            "Active AI investment — internal roadmap referenced by Unity but not yet productized for external proof",
        ]),
        Spacer(1, 0.1 * inch),
        callout_box(
            "<b>Gap:</b> M&amp;M proof points are thin compared to a B2B SaaS playbook. "
            "Recommended action: ship 1 short case study per completed integration (JM Green, "
            "Long Cook &amp; Samsa, LBC International) in the next 60 days, structured "
            "Challenge → Integration approach → Year-1 outcomes for the partner, the team, "
            "and the clients."
        ),
    ]


def build_section_4():
    out = [
        Paragraph("04 &nbsp; Target Verticals", H1),
        Paragraph("Two priority tiers, seven distinct verticals", H2),
        p(
            "The M&amp;M ICP is a tiered list of seven specific service verticals. Tier 1 is "
            "M&amp;M's core service line (right-to-win is high, conversion expected to be "
            "stronger). Tier 2 is adjacencies where M&amp;M is nascent but actively wants to "
            "expand into."
        ),
        Spacer(1, 0.05 * inch),
    ]

    verticals = [
        # name, tier, confidence, why this vertical, size sweet spot, pain angle, signals, message frame
        (
            "Midwestern Tax &amp; Assurance Firms",
            "1 (core)",
            "Client-confirmed",
            "M&amp;M's core service line. They already serve this market. Brand recognition is highest with these firms. Right-to-win is concrete.",
            "$1M–$5M EBITDA  •  3–200 employees  •  Midwest Tier 2 cities, OH priority",
            "Talent retention impossibility, AI gap, succession black hole.",
            "New managing partner (last 90 days), partner retirement announced, IPA Top-500 ranking movement, OSCPA event attendance.",
            "Joining M&amp;M = your bench + our depth, without losing your name on the door.",
        ),
        (
            "Specialty Tax — SALT / Cost Seg / R&amp;D",
            "1 (core)",
            "Client-confirmed",
            "M&amp;M wants more specialty tax inside the platform. These firms are typically expert-led, 5–25 people, and aging out.",
            "$1M–$5M EBITDA  •  5–25 employees  •  Nationwide acceptable, Midwest preferred",
            "Single-product risk, no succession, can't sell into mid-market accounts without national footprint.",
            "Senior partner retirement, IPA recognition, major case win, TEI / COST conference engagement.",
            "Plug your specialty into a 100-year platform with cross-sell pipeline already built.",
        ),
        (
            "IAG / Forensic Accounting",
            "1 (core)",
            "Client-confirmed",
            "M&amp;M has a strong IAG practice and wants to consolidate. Insurance carriers and large law firms are the channel partners.",
            "$1M–$5M EBITDA  •  5–50 employees  •  Nationwide",
            "Boutique firms can't scale; case-driven revenue volatility; carrier consolidation pressuring panel spots.",
            "New referral relationship with a major insurance carrier or law firm, ACFE conference engagement, major case win announced.",
            "Carriers want one platform. Be on the inside of it.",
        ),
        (
            "Ohio CPA Firms",
            "1 (core)",
            "Client-confirmed",
            "Geographic density advantage. Highest probability of warm AGN connections. Smallest physical mailer cost.",
            "$1M–$5M EBITDA  •  3–200 employees  •  OH (all metros, Tier 2 priority)",
            "AI overwhelm, talent leaving for larger firms, no exit plan, watching Citrin/Aprio buy peers.",
            "OSCPA event attendance, AGN membership, Best Places to Work Ohio award, leadership transition.",
            "You don't have to move firms to stop feeling alone — M&amp;M is the platform that already gets you.",
        ),
        (
            "Litigation Support &amp; Expert Witness",
            "2 (adjacency)",
            "Client-confirmed",
            "M&amp;M is nascent here but actively expanding. Cross-sell with IAG and forensic engineering.",
            "$500K–$5M EBITDA  •  3–30 employees  •  Nationwide",
            "Lumpy revenue, no marketing function, partner age-out, hard to win panel spots without scale.",
            "Major case engagement announced, NACVA / SEAK conference attendance, partner retirement.",
            "Stop competing for panel spots alone — join a platform carriers already trust.",
        ),
        (
            "Actuarial Consulting",
            "2 (adjacency)",
            "Client-confirmed",
            "Smaller subset M&amp;M wants in the platform. Tightly aligned with insurance / forensic / litigation cross-sell.",
            "$500K–$5M EBITDA  •  3–25 employees  •  Nationwide",
            "Highly technical, single-point-of-failure leadership, no clear succession, AI workflow gaps.",
            "CAS / AAA conference activity, new principal hire, fractional CFO/COO hire (pre-sale prep).",
            "Plug a technical practice into a multi-discipline national platform without losing identity.",
        ),
        (
            "Forensic Engineering / Accident Reconstruction",
            "2 (adjacency)",
            "Client-confirmed",
            "Adjacency to IAG. Carrier and law-firm referral channels overlap.",
            "$500K–$5M EBITDA  •  5–50 employees  •  Nationwide",
            "Expert witnesses age out, capacity-bound by senior experts, no junior pipeline.",
            "SEAK / NAFE conference activity, retirement of named expert, IPA-style ranking change.",
            "Your expertise + our carrier relationships + our infrastructure = next 10 years of growth without you carrying it.",
        ),
    ]

    rows = [["Vertical", "Tier", "Size sweet spot", "Why now", "Top signal"]]
    for name, tier, _conf, why, size, _pain, signals, _frame in verticals:
        top_signal = signals.split(",")[0].strip().rstrip(".")
        rows.append([name, tier, size, why, top_signal])

    out.append(styled_table(
        rows,
        col_widths=[1.5 * inch, 0.7 * inch, 1.4 * inch, 1.7 * inch, 1.4 * inch],
    ))
    out.append(Spacer(1, 0.15 * inch))

    for name, tier, conf, why, size, pain, signals, frame in verticals:
        out.append(Paragraph(name + f"  &nbsp;<font color='#13A3A3'>(Tier {tier})</font>", H3))
        out.append(p(f"<b>Confidence:</b> {conf}", BODY_TIGHT))
        out.append(p(f"<b>Why this vertical:</b> {why}", BODY_TIGHT))
        out.append(p(f"<b>Size sweet spot:</b> {size}", BODY_TIGHT))
        out.append(p(f"<b>Vertical-specific pain:</b> {pain}", BODY_TIGHT))
        out.append(p(f"<b>Signals &amp; triggers:</b> {signals}", BODY_TIGHT))
        out.append(p(f"<b>Message frame:</b> {frame}", BODY_TIGHT))
        out.append(Spacer(1, 0.05 * inch))

    out.append(Spacer(1, 0.1 * inch))
    out.append(Paragraph("Unity's broader thematic verticals (future portco activations)", H2))
    out.append(p(
        "When future portfolio companies activate, the target list will be built off these "
        "Unity-level themes. Each one will get its own playbook section when the time comes."
    ))
    out.extend(bullets([
        "<b>Pool services</b> — fragmented residential / commercial pool care; Aqusag is the activated portco.",
        "<b>Tax &amp; accounting</b> — M&amp;M (live).",
        "<b>Plumbing &amp; HVAC</b> — residential services roll-up theme.",
        "<b>Legal services</b> — boutique / mid-market law and adjacencies.",
    ]))
    out.append(p(
        "<i>Yardmaster (commercial landscaping) operates outside the four named verticals but "
        "is an active Unity portco running on the same Kinetyca infrastructure — playbook "
        "lives in a separate document.</i>"
    ))
    return out


def build_section_5():
    out = [
        Paragraph("05 &nbsp; Ideal Customer Profiles &amp; Personas", H1),
        Paragraph("Who picks up the phone", H2),
        p(
            "The buyer is always the firm owner — managing partner, CEO, founder, or "
            "co-founder. Below are the persona profiles by vertical. Executive assistants "
            "are <b>not</b> targeted (client-confirmed: David Turewicz on 2026-05-29)."
        ),
    ]

    rows = [["Persona", "Vertical", "Decision-maker reality", "Skip when"]]

    personas = [
        (
            "Managing Partner / Founder",
            "Midwest CPA Firms (OH priority)",
            "20–30 years at the firm. Book of business under their name. AI strategy = 'we'll figure it out.' Hiring next senior accountant is harder every year. Knows the firm is worth something but has no exit path.",
            "Already in a Citrin / Aprio / Forvis LOI. Recently transitioned ownership internally.",
        ),
        (
            "CFO / Owner",
            "Specialty Tax (SALT / R&amp;D / Cost Seg)",
            "Expert-led firm. They <i>are</i> the practice. Worried about what happens when they slow down. Quietly proud of the niche they built.",
            "Already part of a national specialty platform. Single-client risk &gt; 40%.",
        ),
        (
            "Founder / Lead Forensic Partner",
            "IAG / Forensic Accounting",
            "Case-driven revenue creates feast-or-famine. Most clients are insurance carriers or large law firms. Panel spot anxiety. Carrier consolidation a real threat.",
            "Already lost panel relationships. Niche too narrow for cross-sell into M&amp;M services.",
        ),
        (
            "Managing Partner",
            "Ohio CPA — IPA-ranked",
            "Has a 30-year client base. Has watched two peers join Citrin in the past 18 months. Skeptical of PE roll-ups but worried about being left behind.",
            "Already publicly committed to staying independent for cultural reasons. Generational transition in progress.",
        ),
        (
            "Lead Expert / Practice Owner",
            "Litigation Support / Expert Witness",
            "Practice = personal brand. Recruitment is impossible. No marketing function. Revenue lumpy. Knows the practice is hard to sell as-is.",
            "Has named successor. Recently formed JV with a national firm.",
        ),
        (
            "Principal Actuary",
            "Actuarial Consulting",
            "Technical leader with no business-building bandwidth. Backlog &gt; capacity. Two senior actuaries hold 70% of the IP.",
            "Acquired by a national actuarial group in last 24 months. Less than $500K EBITDA.",
        ),
        (
            "Founding Engineer / Lead Expert",
            "Forensic Engineering / Accident Reconstruction",
            "Expertise concentrated in 1–2 people. Cases referred by 4–6 trusted law firms. No junior pipeline. Senior expert near retirement.",
            "Senior expert already withdrawn from testifying. Sole-proprietor with no team.",
        ),
    ]

    for persona, vertical, reality, skip in personas:
        rows.append([persona, vertical, reality, skip])

    out.append(styled_table(
        rows,
        col_widths=[1.4 * inch, 1.4 * inch, 2.4 * inch, 1.5 * inch],
    ))
    out.append(Spacer(1, 0.15 * inch))

    out.append(Paragraph("Job-title taxonomy (Apollo / Sales Nav filters)", H2))
    out.extend(bullets([
        "<b>Primary:</b> CEO  •  President  •  Owner  •  Founder  •  Co-Founder  •  Managing Partner  •  Partner",
        "<b>Secondary (when accessible):</b> CFO  •  Chief Operating Officer",
        "<b>Explicitly excluded (client-confirmed):</b> Executive Assistant to CEO / CFO",
    ]))

    out.append(Paragraph("Buyer behavior reality check", H3))
    out.append(callout_box(
        "<b>This is not B2B SaaS.</b> A firm owner thinks about selling for 5–7 years before "
        "they transact. The first email is the start of a multi-year warming process. KPI "
        "framing has to match: number-of-touches-before-meeting and number-of-touches-before-LOI "
        "are the leading indicators, not reply rate on a single email."
    ))
    return out


def build_section_6():
    return [
        Paragraph("06 &nbsp; Pain-to-Value Mapping", H1),
        Paragraph("The four pain points that move M&amp;M targets", H2),
        p(
            "Every pain has a value prop. Every value prop has an outcome. No orphans. The "
            "four below are the ones the client explicitly confirmed on 2026-05-29 and "
            "wrote down in the M&amp;M UVP document."
        ),
        Spacer(1, 0.1 * inch),
        Paragraph("Pain 1 &nbsp;—&nbsp; No viable succession plan", H3),
        p(
            "<b>The owner's words:</b> 'I've spent 25 years building this book. There's no one "
            "internal ready to buy me out at fair value. I don't want to sell to a stranger.' "
            "Most small-firm owners stay until they can't, then watch the value evaporate."
        ),
        p("<b>M&amp;M value prop:</b> A structured, respectful transition — real compensation, defined runway, confidence that clients and staff are in good hands."),
        p("<b>Outcome:</b> Owner exits with captured value + retained equity in the larger M&amp;M platform. Continues working as long as they want. Clients keep their team."),

        Paragraph("Pain 2 &nbsp;—&nbsp; Service gaps cost clients", H3),
        p(
            "<b>The owner's words:</b> 'My best client did an acquisition and now needs "
            "transaction advisory. We had to refer it out. Three referrals later they were "
            "gone.' Every gap is a leak."
        ),
        p("<b>M&amp;M value prop:</b> Forensic, international tax, transaction advisory, wealth management, ESOP, R&amp;D credits — under one roof, available to your clients immediately."),
        p("<b>Outcome:</b> Client attrition risk drops. Wallet share per client expands. Same partner relationship, broader platform behind it."),

        Paragraph("Pain 3 &nbsp;—&nbsp; Talent acquisition is broken", H3),
        p(
            "<b>The owner's words:</b> 'The best junior leaves for a Big 4 in two years. We "
            "can't compete on comp, can't compete on the brand on the resume, and our tech "
            "stack is embarrassing.'"
        ),
        p("<b>M&amp;M value prop:</b> National brand, structured training, 4.0 Glassdoor culture, Best Places to Work recognition — a recruiting story you can't build alone."),
        p("<b>Outcome:</b> Staff stay longer. Junior pipeline builds. Client relationships protected through transition."),

        Paragraph("Pain 4 &nbsp;—&nbsp; AI is coming and small firms can't respond", H3),
        p(
            "<b>The client called this <i>the</i> biggest pain.</b> 'Big firms are investing "
            "heavily. We're watching from the sidelines, not sure what to buy, what to learn, "
            "or how to retrain. Clients are starting to ask what we're doing with AI and the "
            "honest answer is not much.'"
        ),
        p("<b>M&amp;M value prop:</b> Active AI investment with a practical roadmap. Tools already in deployment, training already running. Skip years of expensive trial and error."),
        p("<b>Outcome:</b> Margin protection. Credible answer to 'what are you doing with AI?' Practice stays relevant through the next 5 years instead of eroding."),

        Spacer(1, 0.1 * inch),
        Paragraph("Three objections, three defuses", H2),
        *bullets([
            "<b>'I don't want to lose our culture or our client relationships.'</b> &rarr; Your culture is why we're interested — we build around it, not over it.",
            "<b>'I'm not ready to retire — I still want to be active.'</b> &rarr; Joining M&amp;M is a growth move, not a retirement move. You get to buy into the broader platform.",
            "<b>'We've heard acquisition processes are disruptive.'</b> &rarr; We've refined our integration process specifically to protect the clients and staff you've spent years building.",
        ]),
        Spacer(1, 0.1 * inch),
        callout_box(
            "<b>Status-quo cost framing for copy:</b> 'Staying independent is increasingly a "
            "value-destruction path in a consolidating industry. The window narrows every "
            "quarter. A firm that could command a strong multiple today becomes a bolt-on at "
            "a discount in five years.'"
        ),
    ]


def build_section_7():
    return [
        Paragraph("07 &nbsp; Signals, Triggers &amp; Timing", H1),
        Paragraph("The signal hierarchy", H2),
        p(
            "Random LinkedIn engagement signals are mostly noise — buyers will respond to be "
            "polite even when they have zero buying intent. Sounak Banerji explicitly called "
            "this out on the 2026-05-29 call. What we actually want are <b>revealed-preference "
            "signals</b>: actions the target took that only make sense if they're thinking "
            "about selling."
        ),
        Spacer(1, 0.1 * inch),
        Paragraph("Tier 1 — Revealed-preference signals (highest intent)", H3),
        *bullets([
            "<b>Practice-valuation tool completion</b> — proposed lead-magnet build (Sounak): an interactive 'what's your firm worth?' tool. Anyone who fills it in is signaling intent.",
            "<b>Existing AGN-network connection</b> — M&amp;M is an AGN member; ~30 years of relationships across 300+ peer firms. A warm intro through AGN beats any cold signal.",
            "<b>Engagement with PE-consolidator content (Citrin / Aprio / Forvis / JS Held)</b> — anyone liking, commenting on, or sharing those firms' M&amp;A content is in active consideration.",
            "<b>Reactivation of a previously-paused conversation</b> — ~20 cold M&amp;A targets that previously declined or went quiet. Trigger to reach back: new circumstance (award, AI announcement, peer joined a platform).",
        ]),
        Paragraph("Tier 2 — Structural transition signals (high probability)", H3),
        *bullets([
            "<b>New managing partner</b> in last 90 days — succession unresolved.",
            "<b>Partner retirement or departure announced</b> — firm future destabilized.",
            "<b>First-time hire of CFO or COO</b> — classic pre-sale professionalization.",
            "<b>Senior role open 90+ days</b> — they can't compete for talent (exactly what M&amp;M solves).",
            "<b>Hiring a corporate-development / BD role</b> — growth or transaction intent.",
        ]),
        Paragraph("Tier 3 — Recognition / ego triggers (warm hooks)", H3),
        *bullets([
            "<b>IPA Top-500 ranking change</b> — both improvement and decline are valid hooks (people respond to congratulations; decline signals receptivity).",
            "<b>Best Places to Work / regional business excellence</b> — easy warm outreach, high open rate.",
            "<b>Major case win announced</b> (litigation / forensic verticals) — validates capability M&amp;M wants to acquire.",
            "<b>New insurance-carrier or law-firm referral relationship</b> (IAG, litigation, forensic engineering) — channel partnership signals.",
        ]),
        Paragraph("Composite filters (David's framing)", H3),
        callout_box(
            "Single signals are weak. Combine them. Example:<br/><br/>"
            "<b>'Growth stalling' + 'CEO age 55+' + 'no announced successor' + 'IPA flat for 3 years'</b> "
            "= high-probability composite even though no single component triggers on its own."
        ),
        Paragraph("Explicitly NOT useful", H3),
        *bullets([
            "Generic LinkedIn likes on industry posts (false-positive noise).",
            "Funding rounds / VC news (irrelevant to LMM private services).",
            "Generic 'new job started' notifications.",
            "Anything that triggers a polite-response loop without buying intent.",
        ]),
        Paragraph("Timing window", H3),
        p(
            "The buyer's decision window is <b>5–7 years</b>. Don't optimize for first-touch "
            "reply rate; optimize for staying-on-the-list and graduated touches. Quarterly "
            "value-add touches (industry report, AI-readiness email, peer-call invite) sustain "
            "the relationship until the trigger lands."
        ),
    ]


def build_section_7b():
    return [
        Paragraph("07b &nbsp; Workflow, Channels &amp; Cold-Call Orchestration", H1),
        callout_box(
            "<b>The biggest hole in the M&amp;A process is cold calling.</b> Kelly was "
            "explicit on the 2026-05-26 call: nobody wants to do it, CEOs/partners are too "
            "senior, the BD team is two people. Today the call work is outsourced to "
            "Inflection Point (a buy-side broker / call shop). The Kinetyca engine has to be "
            "designed around this constraint, not over it."
        ),
        Paragraph("Cold-call orchestration rule", H2),
        p(
            "Pre-qualify a tight tier-1 call list (revealed-preference signals + warm AGN "
            "connections) and hand off <b>5–10 calls per week max</b> to Jim / Andy. Volume "
            "tail (~25–40 calls/week) goes to Alex Dieste, Olivia, Maya — never to the M&amp;M "
            "CEOs. If a portco hires its own corp-dev person (as Tropolis, Amplio, Catam "
            "did), their internal capacity replaces the Unity-side tail handlers."
        ),
        Paragraph("CRM architecture (M&amp;M specific)", H2),
        *bullets([
            "<b>HubSpot</b> — outbound CRM. The full ~1,500-contact universe lives here. M&amp;A env must be siloed from M&amp;M's existing sales / recruiting envs. Cost scales with contact count — watch volume.",
            "<b>DealCloud</b> — actionable-pipeline CRM (PE-purpose-built). Only ~10 / year graduate from HubSpot to DealCloud. Weak API, no good integration with Apollo / outbound tools.",
            "<b>Apollo</b> — list building + outreach. HubSpot integration is the reason this stays in the stack despite EmailBison being preferred for sending.",
            "<b>EmailBison</b> — Kinetyca's sending tool. Per-portco workspace. Client validated historical Smartlead → EmailBison switch doubled positive reply rates.",
        ]),
        Paragraph("Per-portco channel mix (intel for future Unity activations)", H2),
        styled_table(
            [
                ["Portco", "Internal call resource", "Channel mix", "Notes"],
                ["Tropolis", "FT marketing + FT cold caller", "Most advanced — trigger campaigns on tech sunsetting / industry challenges", "HubSpot for both M&amp;A and sales (siloed envs)"],
                ["Amplio", "Corp-dev person calling", "7-step Apollo: email/email/call/call/email + Concert parallel dialing", "LinkedIn-engagement signal play validated here"],
                ["Catam", "Cam handles cold calling", "Phone-rich, low email coverage; recently shipped first physical-mail batch", "HubSpot"],
                ["Bing", "Scott (CEO) calls ~20 / week", "Tier-1 list ~150 people", "Smallest call universe in the portfolio"],
                ["Yardmaster", "Sounak BD team + Joanna / Mike (client)", "Phone-rich, low email coverage; field-services", "Separate Kinetyca brain file"],
                ["M&amp;M (live)", "Jim, Andy (CEOs, hot only) + Alex D, Olivia, Maya (tail)", "Email + LinkedIn + cold call + tier-1 physical mail + conferences", "HubSpot env to be built inside existing M&amp;M instance"],
            ],
            col_widths=[1.0 * inch, 1.4 * inch, 2.6 * inch, 1.7 * inch],
        ),
        Spacer(1, 0.1 * inch),
        Paragraph("Physical-mail process (M&amp;M tier-1 only)", H2),
        p(
            "Existing client process (Kelly, 2026-05-26): Claude drafts a custom letter using "
            "researched parameters → printed → physically signed by Jim or Andy → shipped via "
            "UPS with delivery confirmation. Reserve for the top 10–15 named tier-1 prospects "
            "where the per-touch cost is justified. Frame discipline matters: physical mail "
            "only amplifies a good offer — it cannot save a weak one. Lock the email copy "
            "first, then translate the winning value prop into the letter."
        ),
        Paragraph("Sequence architecture (M&amp;M default)", H3),
        *bullets([
            "<b>Email 1</b> (lead-magnet pitch) — Operator-to-Operator Peer Call. New thread.",
            "<b>Email 2</b> (service-offer pitch) — succession or AI angle, depending on signal. <b>New thread, NOT a follow-up.</b> Never references Email 1, never says 'circling back.'",
            "<b>LinkedIn</b> — connection request + light engagement on tier-1 prospects in parallel.",
            "<b>Cold call</b> — fired only when signals stack (revealed-preference or composite Tier-2). Routed by tier.",
            "<b>Physical mail</b> — top 10–15 prospects only. After email copy is proven.",
        ]),
    ]


def build_section_8():
    return [
        Paragraph("08 &nbsp; Cold Email Messaging Angles", H1),
        Paragraph("Three lead magnets, ranked", H2),
        *bullets([
            "<b>Operator-to-Operator Peer Call</b> (client-pushed) — connect prospect with a partner at a firm that already joined M&amp;M, no M&amp;M staff on the call. Lowest friction, highest trust.",
            "<b>AI Readiness Review</b> — entry-level paid (concept). M&amp;M walks the prospect through what AI deployment in their specific practice area would look like, based on M&amp;M's live workflows.",
            "<b>Practice Valuation</b> — entry-level guaranteed free. Direct revealed-preference trigger.",
        ]),
        Spacer(1, 0.1 * inch),
        Paragraph("Three messaging angles per vertical", H2),

        Paragraph("Angle A — Succession-driven (works across all 7 verticals)", H3),
        *bullets([
            "Hook: <i>'25 years building the firm, and the only succession plan is to keep working.'</i>",
            "Value lead: <b>Structured transition with retained equity</b> — not a sale, a platform.",
            "Proof: JM Green integration story (or AGN peer call).",
            "Problem solved: <i>fading-out as the exit.</i>",
            "Subject direction: <code>succession path</code>",
        ]),

        Paragraph("Angle B — Service-gap revenue leak (Tier 1 CPA + Specialty Tax)", H3),
        *bullets([
            "Hook: <i>'Your best clients are referring out the work you can't do. Eventually they stop coming back.'</i>",
            "Value lead: <b>Forensic, transaction advisory, R&amp;D, wealth — same partner relationship, new platform behind it.</b>",
            "Proof: Long Cook &amp; Samsa expanded their client wallet share by &lt;X&gt;% post-integration. (Need to verify specific stat with client.)",
            "Problem solved: <i>watching your best clients quietly drift to a national.</i>",
            "Subject direction: <code>cross-sell gap</code>",
        ]),

        Paragraph("Angle C — AI disruption (universal but strongest in CPA &amp; specialty tax)", H3),
        *bullets([
            "Hook: <i>'When your clients ask what you're doing with AI, what's the answer?'</i>",
            "Value lead: <b>An AI roadmap that's already running</b> — tools, training, retrained staff. Not a slide.",
            "Proof: 'M&amp;M is one of the few mid-market firms actively building AI capability in-house.' (Use cautiously — verify specific tooling claims before naming.)",
            "Problem solved: <i>watching AI compress margins from the outside.</i>",
            "Subject direction: <code>ai roadmap</code>",
        ]),

        Paragraph("Angle D — Consolidation defense (CPA + adjacencies)", H3),
        *bullets([
            "Hook: <i>'Two of your peers joined Citrin in the last 18 months. Staying independent is harder every year.'</i>",
            "Value lead: <b>Be the consolidator inside a 100-year platform, not the bolt-on three years from now.</b>",
            "Proof: Reference Plante Moran, Citrin Cooperman, Aprio — frame as market context, not direct comparison.",
            "Problem solved: <i>getting squeezed as the local independent.</i>",
            "Subject direction: <code>market math</code>",
        ]),

        Paragraph("Angle E — IAG / forensic-specific carrier channel", H3),
        *bullets([
            "Hook: <i>'Insurance carriers are consolidating panels. Boutique forensic firms are losing seats.'</i>",
            "Value lead: <b>M&amp;M's existing carrier relationships + your case expertise = panel stability.</b>",
            "Proof: Reference current carrier channel partnerships (verify with Jim / Andy before naming carrier names).",
            "Problem solved: <i>case pipeline volatility.</i>",
            "Subject direction: <code>panel risk</code>",
        ]),

        Paragraph("Subject-line discipline", H3),
        callout_box(
            "<b>Max 3 words. All lowercase except first letters of company / person names.</b> "
            "No punctuation. The point is to look like a peer email, not marketing copy. "
            "Examples: <code>succession path</code>, <code>OSCPA follow-up</code>, "
            "<code>AGN intro</code>, <code>ai roadmap</code>, <code>panel risk</code>."
        ),
        p(
            "<b>Email length:</b> 50–80 words. Two emails per thread, two threads per sequence. "
            "Email 1 = lead-magnet pitch (peer call). Email 2 = service-offer pitch (succession "
            "or AI). Email 2 is a new thread, not a follow-up; never says 'circling back' or "
            "'just checking in.'"
        ),
        Spacer(1, 0.1 * inch),
        Paragraph("PS-line variable rotation", H3),
        *bullets([
            "PS reference to AGN: <i>P.S. We're seeing more AGN firms move on this — happy to share what they've considered.</i>",
            "PS reference to AI: <i>P.S. If the AI question is the one keeping you up, that's the most useful 30 minutes you'll spend this quarter.</i>",
            "PS reference to peer call: <i>P.S. The peer call is just two firm owners on a Zoom — no M&amp;M staff, no agenda.</i>",
            "PS reference to milestone: <i>P.S. Saw the [IPA ranking / Best Places to Work / case announcement] — well done.</i>",
        ]),
    ]


def build_section_9():
    return [
        Paragraph("09 &nbsp; AI-Identified Opportunities", H1),
        callout_box(
            "<b>Unvalidated:</b> Every item in this section is a hypothesis surfaced by the "
            "research pass that the client has <i>not</i> explicitly confirmed. Treat as a "
            "discussion list for the next strategy call, not strategy."
        ),
        Spacer(1, 0.1 * inch),
        Paragraph("1. Build the practice-valuation tool as a productized lead magnet", H3),
        p(
            "Sounak floated this on the 2026-05-29 call. Recommend prioritizing it. It is the "
            "single highest-intent signal available — anyone who fills it in is revealing they "
            "are thinking about a transaction. The build can be a simple Claude-powered "
            "interactive form embedded on m-m.com that asks 8–12 firm parameters and returns "
            "a range. Promotion via email + LinkedIn drives traffic. Backend tags the "
            "submitter for tier-1 follow-up."
        ),
        Paragraph("2. AGN-network warm-intro engine", H3),
        p(
            "Kelly Heerwagen identified AGN activation as the #1 highest-priority play. "
            "Currently it is manual. Worth a small Clay / Swarm build to (a) export M&amp;M "
            "team LinkedIn connections, (b) cross-reference against AGN membership rolls, "
            "(c) auto-generate 'do you know X?' emails to mutual connections. Compounds "
            "every quarter."
        ),
        Paragraph("3. Vertical-specific 'State of [Industry]' reports", H3),
        p(
            "4–6 page market reports per target vertical (forensic accounting, actuarial, "
            "specialty tax, etc.) sent as gifts to named targets. Position M&amp;M as "
            "thought leader before the M&amp;A conversation starts. Low cost, high warmth, "
            "produces follow-up reasons for 12 months."
        ),
        Paragraph("4. Conference-speaker positioning before outreach", H3),
        p(
            "Each vertical has a 'home' conference (ACFE, NACVA, CAS, AAA, TEI, COST, SEAK, "
            "NAFE, OSCPA). Getting Jim or Andy on the agenda as a speaker turns every cold "
            "follow-up into a warm one. Worth 30 days of Olivia / Callie pursuing speaker "
            "slots before the next wave of outbound."
        ),
        Paragraph("5. Tiered named-account list per vertical (15–20 firms each)", H3),
        p(
            "Across the 7 verticals, the right ABM universe is ~100–140 named firms, not a "
            "broad universe of thousands. Phase-1 list build should map managing partner, "
            "tenure, age signals, and any AGN / Unity-network connections per firm before "
            "any outreach launches."
        ),
        Paragraph("6. Reconsider the 'engaging with M&amp;M on LinkedIn' play", H3),
        p(
            "Client (Kelly) listed it as a high-value signal. Sounak pushed back — argued "
            "social engagement signals are largely false positives in M&amp;A. Recommend "
            "running it only against the named tier-1 list, not the broad universe, and "
            "discounting it relative to revealed-preference signals."
        ),
        Paragraph("7. Define the cold-call orchestration before launch", H3),
        p(
            "Jim and Andy will not have time for systematic cold calling. The system needs to "
            "pre-qualify a tight call list (tier-1 prospects with composite signals) and "
            "hand off ~5–10 calls per week, not 50. Olivia / Alex D. handle the longer tail. "
            "This isn't an AI question — it's a workflow definition that should be answered "
            "before live volume goes out."
        ),
    ]


def build_appendix():
    return [
        Paragraph("Appendix — Sources, commercials &amp; gaps", H1),
        Paragraph("Commercials", H2),
        styled_table(
            [
                ["Line item", "Monthly", "Scope"],
                ["Per-portco retainer (M&amp;M)", "$4,500", "List building + copy + sending + reporting per portco"],
                ["Unity-level / theme retainer", "$6,500", "M&amp;A engine build (reusable across portcos in same theme)"],
                ["<b>Pilot combined (Yardmaster + Unity)</b>", "<b>~$11,000</b>", "<b>90-day test balloon</b>"],
                ["Pilot total commitment", "~$33,000", "Across 90 days"],
            ],
            col_widths=[2.6 * inch, 1.3 * inch, USABLE_W - 3.9 * inch],
        ),
        Spacer(1, 0.1 * inch),
        callout_box(
            "<b>Pricing context:</b> most Unity portcos have $0 marketing budget today. "
            "Sounak is internally selling the spend per portco. Keep scope clean and "
            "shippable, avoid bloat. Post-pilot, a tiered low/medium/high model is on the "
            "table once Unity has seen real work-volume per portco profile."
        ),
        Spacer(1, 0.15 * inch),
        Paragraph("Sources used", H2),
        styled_table(
            [
                ["Source", "Type", "Date", "Use"],
                ["Business Dev Assessment - [Meaden &amp; Moore].xlsx", "Drive — 1. Analysis", "2026-05-29", "ICP, social proof, ABM plays, signals"],
                ["UVP and Offer - [Unity].docx", "Drive — 1. Analysis", "2026-05-29", "Unity-level UVP, differentiators, irresistible offer"],
                ["Copy of UVP and Offer - [Meaden and Moore].docx", "Drive — 1. Analysis", "2026-05-29", "M&amp;M UVP, pain points, objections"],
                ["Onboarding | Unity Partners &lt;&gt; Kinetyca", "Fireflies transcript", "2026-05-29", "ICP details, signal hierarchy, ABM ranking"],
                ["Onboarding | Unity Partners &lt;&gt; Kinetyca", "Fireflies transcript", "2026-05-26", "Tool stack, terminology split, CRM architecture, BD team structure, cold-call gap"],
                ["Unity x Kinetyca", "Fireflies transcript", "2026-05-13", "Pricing &amp; scope alignment ($4.5K + $6.5K, 90-day pilot)"],
                ["Sourcing BR (SharePoint link)", "Drive — Additional Information", "2026-05-25", "Reference doc location only"],
                ["Infra Setup [Unity].xlsx", "Drive — Email Infrastructure", "2026-05-14", "Email infrastructure plan (operational, not used here)"],
            ],
            col_widths=[2.4 * inch, 1.4 * inch, 1.0 * inch, 1.9 * inch],
        ),
        Spacer(1, 0.15 * inch),
        Paragraph("Gaps to fill", H2),
        *bullets([
            "<b>Case study quantification.</b> JM Green, Long Cook &amp; Samsa, LBC International need year-1 quantified outcomes (revenue, retention, staff growth) before they go into copy.",
            "<b>Carrier-channel relationships.</b> IAG / forensic angles reference 'M&amp;M's carrier relationships' — get the named carriers cleared for use before launching that angle.",
            "<b>AI-tooling specifics.</b> The AI angle is the strongest pain hook but currently references 'tools in deployment' without naming them. Get a list of named AI workflows running inside M&amp;M to make the claim concrete.",
            "<b>IPA Top-125 / Top-500 rank.</b> Specific current ranking needed for the recognition angle.",
            "<b>Re-engagement list.</b> The ~20-person list of previously-paused M&amp;A conversations lives in HubSpot or in Jim / Andy's heads. Need it exported to start the re-activation play.",
            "<b>Miro board URL.</b> Required for board population (Section deferred — board not yet provided).",
        ]),
        Spacer(1, 0.1 * inch),
        Paragraph("Cadence going forward", H2),
        p(
            "Weekly strategy sync: <b>Fridays 10am Central</b> (11am Eastern), confirmed on "
            "the 2026-05-29 call. First 60 minutes for strategy, then 30 minutes for ops "
            "review from week 2 onward."
        ),
        Paragraph("Document control", H3),
        p(
            "<b>Version:</b> 1.0  •  <b>Generated:</b> 2026-06-04  •  "
            "<b>Source of truth:</b> github.com/matteof123/Unity  •  "
            "<b>Owner:</b> Matteo Fois (matteo@kinetyca.com)"
        ),
    ]


if __name__ == "__main__":
    build()
