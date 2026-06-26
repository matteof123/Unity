"""Render M&M cold-email copy variations to a well-spaced PDF (draft for client review)."""
from pathlib import Path

from reportlab.lib import colors
from reportlab.lib.enums import TA_LEFT
from reportlab.lib.pagesizes import LETTER
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import inch
from reportlab.platypus import (
    BaseDocTemplate, Frame, KeepTogether, PageTemplate, Paragraph, Spacer, Table, TableStyle,
)

NAVY = colors.HexColor("#0B2545")
TEAL = colors.HexColor("#13A3A3")
GREY = colors.HexColor("#4A5568")
LIGHT = colors.HexColor("#F4F5F7")
AMBER = colors.HexColor("#B7791F")
BORDER = colors.HexColor("#D1D5DB")

OUT = Path(__file__).parent / "mm-email-copy-2026-06-25.pdf"
PAGE_W, PAGE_H = LETTER
MARGIN = 0.85 * inch
USABLE_W = PAGE_W - 2 * MARGIN


def esc(t):
    return t.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


ss = getSampleStyleSheet()
H_TITLE = ParagraphStyle("t", parent=ss["Title"], fontName="Helvetica-Bold", fontSize=21,
                         leading=26, textColor=NAVY, alignment=TA_LEFT, spaceAfter=3)
SUB = ParagraphStyle("s", fontName="Helvetica", fontSize=10, leading=14, textColor=GREY, spaceAfter=2)
SEC = ParagraphStyle("sec", fontName="Helvetica-Bold", fontSize=13.5, leading=17, textColor=TEAL,
                     spaceBefore=8, spaceAfter=8)
LABEL = ParagraphStyle("lab", fontName="Helvetica-Bold", fontSize=9, leading=12, textColor=TEAL, spaceAfter=6)
BODY = ParagraphStyle("b", fontName="Helvetica", fontSize=10.5, leading=15.5,
                      textColor=colors.HexColor("#1A202C"), spaceAfter=7)
SIG = ParagraphStyle("sig", parent=BODY, fontName="Helvetica-Oblique", textColor=GREY, spaceAfter=3)
CLOSE = ParagraphStyle("close", parent=BODY, spaceAfter=1)
PS = ParagraphStyle("ps", fontName="Helvetica", fontSize=9.5, leading=13, textColor=GREY,
                    spaceBefore=4, spaceAfter=0)
NOTE = ParagraphStyle("note", fontName="Helvetica", fontSize=9, leading=13, textColor=GREY)
GATE = ParagraphStyle("gate", fontName="Helvetica-Bold", fontSize=8.5, leading=11, textColor=AMBER, spaceAfter=5)


def card(e):
    flow = [Paragraph(esc(e["label"]), LABEL)]
    if e.get("gated"):
        flow.append(Paragraph("DRAFT — contingent on confirming M&amp;M's AI tooling before use.", GATE))
    for p in e["paras"]:
        flow.append(Paragraph(esc(p), BODY))
    if e.get("closing"):
        flow.append(Paragraph(esc(e["closing"]), CLOSE))
    flow.append(Paragraph("{Signature}", SIG))
    flow.append(Paragraph(esc(e["ps"]), PS))
    t = Table([[flow]], colWidths=[USABLE_W])
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), colors.white),
        ("BOX", (0, 0), (-1, -1), 0.6, BORDER),
        ("LINEBEFORE", (0, 0), (0, -1), 3, TEAL),
        ("LEFTPADDING", (0, 0), (-1, -1), 15), ("RIGHTPADDING", (0, 0), (-1, -1), 15),
        ("TOPPADDING", (0, 0), (-1, -1), 13), ("BOTTOMPADDING", (0, 0), (-1, -1), 13),
    ]))
    return KeepTogether([t, Spacer(1, 0.16 * inch)])


def notebox(text):
    t = Table([[Paragraph(text, NOTE)]], colWidths=[USABLE_W])
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), LIGHT), ("BOX", (0, 0), (-1, -1), 0.5, TEAL),
        ("LEFTPADDING", (0, 0), (-1, -1), 12), ("RIGHTPADDING", (0, 0), (-1, -1), 12),
        ("TOPPADDING", (0, 0), (-1, -1), 9), ("BOTTOMPADDING", (0, 0), (-1, -1), 9),
    ]))
    return t


PS_CULTURE = "PS We build around what works, not over it. But if not relevant, please let me know."
PS_GROWTH = "PS Joining is a growth move, not a retirement move. But if not relevant, please let me know."
PS_CULTURE2 = "PS Your culture is why we're interested. But if not relevant, please let me know."
PS_E2 = "P.S. If this isn't relevant to you, please let me know."

TEST_A = [
    {"label": "Test A · #1 · T&A · trigger: new managing partner · 80 words", "ps": PS_CULTURE, "paras": [
        "Hi Dave",
        "Well done on your work at Brenner & Co. I've seen how the firm has handled its leadership handover.",
        "When we work with tax and assurance owners, what we see is no internal successor who can buy them out at fair value, so the firm faces a slow fade.",
        "Meaden & Moore gives you a real exit and a deeper platform under your own name.",
        "We have done this for JM Green and Long Cook & Samsa.",
        "Want more information?"]},
    {"label": "Test A · #2 · T&A · trigger: new office / expansion · 78 words", "ps": PS_GROWTH, "paras": [
        "Hi Karen",
        "Well done on your work at Hale & Reuter. I've seen how you opened the new Columbus office this year.",
        "When we work with tax and assurance owners, what we see is good clients drifting to bigger firms for the forensic, international tax, and wealth work they have to refer out.",
        "Meaden & Moore brings those services in house, so the referrals run toward you.",
        "We have done this for LBC International and ChainRing Advisors.",
        "Want more information?"]},
    {"label": "Test A · #3 · IAG · trigger: major case win · 80 words", "ps": PS_CULTURE, "paras": [
        "Hi Mark",
        "Well done on your work at Keller Forensic. I've seen the coverage of your recent fraud case win.",
        "When we work with forensic accounting owners, what we see is panel seats squeezed by consolidation, and the practice riding on one or two experts with no pipeline behind them.",
        "Meaden & Moore gives you a national forensic platform and the carrier relationships to match.",
        "Our own IAG group has done this for insurers for over half a century.",
        "Want more information?"]},
    {"label": "Test A · #4 · T&A · trigger: Best Places to Work award · 76 words", "ps": PS_CULTURE2, "paras": [
        "Hi Susan",
        "Well done on your work at Patten Group. I've seen you were named a Best Place to Work again.",
        "When we work with tax and assurance owners, what we see is the best staff leaving for larger firms with more structure, better benefits, and a clearer path up.",
        "Meaden & Moore gives your team national-firm careers without you losing the culture you built.",
        "We have done this for JM Green and LBC International.",
        "Want more information?"]},
    {"label": "Test A · #5 · IAG · trigger: new carrier relationship · 78 words", "ps": PS_GROWTH, "paras": [
        "Hi Tom",
        "Well done on your work at Vance Investigative. I've seen you picked up a new national carrier relationship.",
        "When we work with forensic accounting owners, what we see is more demand than a two-partner shop can staff, and no clear answer for who runs it in ten years.",
        "Meaden & Moore gives you the bench to take that work without turning it away.",
        "Our own IAG group has served insurers for over half a century.",
        "Want more information?"]},
]

TEST_B = [
    {"label": "Test B · #1 · T&A · trigger: IPA Top 500 · 61 words", "ps": PS_GROWTH, "paras": [
        "Hey Karen,",
        "Well done on making the IPA Top 500 again this year. When you eventually step back, who has the capital to buy you out and keep the firm independent?",
        "Meaden & Moore is built so you get that exit without the name coming off the door.",
        "We worked with companies like Long Cook & Samsa and LBC International.",
        "Want more information?"]},
    {"label": "Test B · #2 · T&A · trigger: Forbes recognition (succession poke) · 64 words", "ps": PS_CULTURE, "paras": [
        "Hey Dave,",
        "Well done on the Forbes Best-in-State recognition. When your senior partners step back, how much of the book leaves with them, and how much is already drifting to bigger firms for work you refer out?",
        "Meaden & Moore brings forensic, international tax, and wealth in house, so those clients stay yours.",
        "We worked with companies like JM Green and ChainRing Advisors.",
        "Want more information?"]},
    {"label": "Test B · #3 · IAG · trigger: case win (succession poke) · 62 words", "ps": PS_CULTURE, "paras": [
        "Hey Mark,",
        "Well done on the verdict in your recent engagement. If your two senior experts stepped back tomorrow, who carries the casework and the carrier relationships into the next decade?",
        "Meaden & Moore gives you a national forensic bench and carrier reach, so the practice outlasts any one expert.",
        "Our own IAG group has served insurers for over half a century.",
        "Want more information?"]},
    {"label": "Test B · #4 · T&A · trigger: first COO (AI poke) · 65 words", "ps": PS_CULTURE, "paras": [
        "Hey Susan,",
        "Well done on bringing on your first COO. When your clients ask what the firm is doing with AI, is the honest answer still \"not much,\" even as the big firms invest heavily?",
        "Meaden & Moore is investing in exactly this, so you can adopt AI without betting the firm on it.",
        "We worked with companies like LBC International and JM Green.",
        "Want more information?"]},
    {"label": "Test B · #5 · T&A · trigger: senior role open 90+ days (talent poke) · 66 words", "ps": PS_GROWTH, "paras": [
        "Hey Tom,",
        "Well done on a strong tax season. That senior role you've had open for months, is it getting harder every year to compete with the bigger firms for the right people?",
        "Meaden & Moore gives your team the careers and resources of a national firm while you stay independent.",
        "We worked with companies like JM Green and Long Cook & Samsa.",
        "Want more information?"]},
]

EMAIL_2 = [
    {"label": "Email 2 · Lead magnet: FirmSight practice valuation (free) · 64 words", "ps": PS_E2, "closing": "All the best,", "paras": [
        "Dave - well done on the Dayton expansion.",
        "We've been working with Ohio tax and assurance owners on a confidential valuation of their practice. The results have been consistent - a clear number in minutes, plus what the firm could be worth on a larger platform.",
        "We can put yours together within days - it's yours to keep, whatever you decide about a conversation.",
        "Open to exploring this?"]},
    {"label": "Email 2 · Lead magnet: Operator-to-Operator Peer Call (push offer) · 61 words", "ps": PS_E2, "closing": "All the best,", "paras": [
        "Dave - well done on the new managing partner stepping up.",
        "We've been connecting owners weighing their options with people who already joined Meaden & Moore. The results have been consistent - a straight conversation, owner to owner, with no one from our side on the call.",
        "We can set yours up within days - no pitch, just the unfiltered version.",
        "Open to exploring this?"]},
    {"label": "Email 2 · Lead magnet: The Founder's Table (Tier-1 dinner) · 62 words", "ps": PS_E2, "closing": "All the best,", "paras": [
        "Dave - well done on the Best Places to Work award.",
        "We've been seating small-firm owners at an informal dinner with three or four others who already joined Meaden & Moore. The results have been consistent - an honest evening, no execs in the room, no agenda.",
        "We can save you a seat at the next one - just owners comparing notes.",
        "Open to exploring this?"]},
    {"label": "Email 2 · Lead magnet: AI Readiness Review (paid) · 67 words", "ps": PS_E2, "closing": "All the best,", "gated": True, "paras": [
        "Dave - well done on the new office.",
        "We've been running AI readiness reviews for tax and assurance firms - a look at where AI fits your specific practice, based on what is already working at Meaden & Moore. The results have been consistent - a clear, practical starting point instead of overwhelm.",
        "We can run yours within days - built around your workflows, not a generic deck.",
        "Open to exploring this?"]},
    {"label": "Email 2 · Lead magnet: AI Demo on Their Own Work · 62 words", "ps": PS_E2, "closing": "All the best,", "gated": True, "paras": [
        "Dave - well done on the leadership transition.",
        "We've been showing firm owners our AI tools running live on a workflow their own team actually does - not slides, their real work. The results have been consistent - owners see in one sitting what used to feel abstract.",
        "We can set yours up within days - your workflow, our tools, side by side.",
        "Open to exploring this?"]},
]


def frame_page(canvas, doc):
    canvas.saveState()
    canvas.setFillColor(NAVY)
    canvas.rect(0, PAGE_H - 0.32 * inch, PAGE_W, 0.32 * inch, fill=1, stroke=0)
    canvas.setFillColor(GREY)
    canvas.setFont("Helvetica", 8)
    canvas.drawRightString(PAGE_W - MARGIN, 0.45 * inch, "Page %d" % doc.page)
    canvas.drawString(MARGIN, 0.45 * inch, "Meaden & Moore — outbound copy — DRAFT for review")
    canvas.restoreState()


def build():
    doc = BaseDocTemplate(str(OUT), pagesize=LETTER, leftMargin=MARGIN, rightMargin=MARGIN,
                          topMargin=0.7 * inch, bottomMargin=0.7 * inch,
                          title="M&M Outbound Email Copy", author="Kinetyca")
    frame = Frame(MARGIN, MARGIN, USABLE_W, PAGE_H - 2 * MARGIN, id="main")
    doc.addPageTemplates([PageTemplate(id="main", frames=[frame], onPage=frame_page)])

    story = [
        Paragraph("Meaden &amp; Moore — Outbound Email Copy", H_TITLE),
        Paragraph("Buy-side M&amp;A program · draft for review · 2026-06-25", SUB),
        Spacer(1, 0.12 * inch),
        notebox(
            "Draft cold-email copy for the M&amp;M buy-side M&amp;A program. Sent from an M&amp;M principal's "
            "address (Apollo, reviewed and sent manually). <b>Email 1</b> runs two A/B templates; "
            "<b>Email 2</b> introduces one lead magnet each. Variable fields (Name, Company, trigger) are "
            "<b>illustrative placeholders</b> — live sends use per-prospect research against real signals. "
            "Proof is intentionally <b>qualitative</b> pending year-1 integration metrics. Email bodies are "
            "<b>60–80 words</b> (excluding salutation, signature, and PS). The two AI lead magnets are "
            "drafted but <b>contingent</b> on confirming M&amp;M's AI tooling before use."),
        Spacer(1, 0.2 * inch),
        Paragraph("Email 1 — Test A (Pain-Outcome template)", SEC),
    ]
    story += [card(e) for e in TEST_A]
    story.append(Paragraph("Email 1 — Test B (Poke-the-Bear template)", SEC))
    story += [card(e) for e in TEST_B]
    story.append(Paragraph("Email 2 — Lead-magnet follow-up (one per magnet)", SEC))
    story += [card(e) for e in EMAIL_2]

    doc.build(story)
    print("Wrote %s" % OUT)


if __name__ == "__main__":
    build()
