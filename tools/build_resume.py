#!/usr/bin/env python3
"""Build assets/Abhinav_Kumar_Resume.pdf.

Recreates the format of the originally uploaded resume (Abhi_resume_2023.pdf:
A4, dark-teal left sidebar with circular photo, serif headings, project
tables) with content synced to the resume site. The Skills section content
is kept exactly as uploaded. No mobile number (kept off, as on the site).

The PDF is generated ASCII-safe (standard fonts, uncompressed content
streams, ASCII85 image stream) so it can be pushed through the GitHub
connector's UTF-8 snapshot push like the site's text files.

Requires: reportlab, Pillow.  Run: python3 tools/build_resume.py
"""
import base64
import io
import os

from PIL import Image
from reportlab.lib.colors import HexColor, white
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.utils import ImageReader
from reportlab.pdfgen import canvas
from reportlab.platypus import Paragraph, Table, TableStyle

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "assets", "Abhinav_Kumar_Resume.pdf")

TEAL = HexColor("#084C41")
INK = HexColor("#1a1a1a")
ROW = HexColor("#F2F2F2")
GRID = HexColor("#084C41")
LINK = HexColor("#7FB3D5")

W, H = A4
SIDEBAR = 186
RX = SIDEBAR + 28          # right column x
RW = W - RX - 24           # right column width
SX = 22                    # sidebar text x
SW = SIDEBAR - SX - 16     # sidebar text width

SERIF = "Times-Bold"
SANS = "Helvetica"
SANSB = "Helvetica-Bold"

PHOTO_B64 = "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"


def style(name, **kw):
    base = dict(fontName=SANS, fontSize=8.8, leading=11.2, textColor=INK)
    base.update(kw)
    return ParagraphStyle(name, **base)


BODY = style("body")
SMALL = style("small", fontSize=8.7, leading=11.2)
CELL = style("cell", fontSize=8.5, leading=10.5)
CELLH = style("cellh", fontName=SANSB, fontSize=8.6, leading=11, textColor=white)
SIDE = style("side", fontSize=9.3, leading=13, textColor=white)
SIDEB = style("sideb", fontName=SANSB, fontSize=9.3, leading=13, textColor=white)


def para(c, text, st, x, y_top, w):
    """Draw paragraph with its top at y_top; return new y_top below it."""
    p = Paragraph(text, st)
    _, h = p.wrap(w, 2000)
    p.drawOn(c, x, y_top - h)
    return y_top - h


def heading(c, text, x, y_top, size=17, color=INK):
    c.setFillColor(color)
    c.setFont(SERIF, size)
    c.drawString(x, y_top - size, text)
    return y_top - size - 8


def bullet(c, text, x, y_top, w, st=BODY, gap=3):
    c.setFillColor(INK)
    c.setFont(SANS, 9)
    c.drawString(x + 2, y_top - 9.5, "\u2022")
    return para(c, text, st, x + 14, y_top, w - 14) - gap


def sidebar_bg(c, page_no):
    c.setFillColor(TEAL)
    c.rect(0, 0, SIDEBAR, H, stroke=0, fill=1)
    c.setFillColor(INK)
    c.setFont(SANS, 9)
    c.drawRightString(W - 28, 14, str(page_no))


def side_heading(c, text, y_top):
    return heading(c, text, SX, y_top, size=15, color=white) - 2


def project_table(c, headers, rows, col_widths, y_top):
    data = [[Paragraph(h, CELLH) for h in headers]]
    for row in rows:
        data.append([Paragraph(str(cell), CELL) for cell in row])
    t = Table(data, colWidths=col_widths)
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), TEAL),
        ("BACKGROUND", (0, 1), (-1, -1), ROW),
        ("GRID", (0, 0), (-1, -1), 0.7, GRID),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 6),
        ("RIGHTPADDING", (0, 0), (-1, -1), 6),
        ("TOPPADDING", (0, 0), (-1, -1), 4),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
    ]))
    _, h = t.wrap(RW, 2000)
    t.drawOn(c, RX, y_top - h)
    return y_top - h


def work_products(c, items, y_top):
    """Boxed 'My work products -' list, as in the original."""
    inner_w = RW - 16
    heights = []
    for it in items:
        p = Paragraph(it, SMALL)
        heights.append(p.wrap(inner_w - 18, 2000)[1] + 3)
    title_h = 15
    box_h = title_h + sum(heights) + 8
    c.setStrokeColor(GRID)
    c.setLineWidth(0.7)
    c.rect(RX, y_top - box_h, RW, box_h, stroke=1, fill=0)
    c.setFillColor(INK)
    c.setFont(SANSB, 9.3)
    c.drawString(RX + 8, y_top - 12, "My work products -")
    y = y_top - title_h - 2
    for it in items:
        c.setFont(SANS, 9)
        c.drawString(RX + 14, y - 9, "-")
        y = para(c, it, SMALL, RX + 26, y, inner_w - 18) - 3
    return y_top - box_h


def page1(c):
    sidebar_bg(c, 1)
    # --- sidebar ---
    photo = Image.open(io.BytesIO(base64.b64decode(PHOTO_B64)))
    c.drawImage(ImageReader(photo), (SIDEBAR - 108) / 2, H - 42 - 108, 108, 108)
    y = H - 42 - 108 - 14
    c.setFillColor(white)
    c.setFont(SERIF, 20)
    c.drawString(SX, y - 20, "Abhinav Kumar")
    y -= 20 + 16
    c.setFont(SANS, 7.2)
    c.saveState()
    t = c.beginText(SX, y)
    t.setCharSpace(0.6)
    t.textOut("SENIOR PRODUCT OWNER / HUMAN")
    c.drawText(t)
    c.restoreState()
    y -= 34
    y = side_heading(c, "Contact", y)
    y = para(c, '<link href="mailto:haha.abhi@gmail.com" color="#7FB3D5">'
                '<u>haha.abhi@gmail.com</u></link>', SIDE, SX, y, SW) - 4
    y = para(c, "Melbourne, Australia", SIDE, SX, y, SW) - 20
    y = side_heading(c, "Links", y)
    for label, url in [
        ("po-abhi.github.io", "https://po-abhi.github.io"),
        ("Personal Git Repo", "https://github.com/po-abhi"),
        ("My LinkedIn", "https://www.linkedin.com/in/abhinav-kumar-06081989/"),
    ]:
        y = para(c, f'<link href="{url}" color="#7FB3D5"><u>{label}</u></link>',
                 SIDE, SX, y, SW) - 3
    y -= 17
    y = side_heading(c, "Experience", y)
    y = para(c, "Senior product leader with 10+ years setting product direction "
                "across banking in Australia, Canada and the UK \u2014 owning "
                "strategy, roadmaps and business outcomes, and leading the "
                "squads and analysts who deliver them.", SIDE, SX, y, SW) - 20

    # --- Skills: content kept exactly as uploaded; do not edit. ---
    y = side_heading(c, "Skills", y)
    skills = [
        ("Agility Tools ( JIRA,Confluence, X-Ray, Zephyr)", 0.78),
        ("Microsoft Office (Word, Excel, Ppt, Sharepoint)", 0.62),
        ("Mock-ups &amp; Process ( Axure , whiteboard, Google drawings, "
         "Figma , Draw.io, Signavio, visio)", 0.72),
        ("Analysis (BigQ,SQL,PostgreSQL,Elastic,Postman)", 0.55),
        ("Visuals (Tableau,TOSCA,Selenium)", 0.48),
    ]
    for label, frac in skills:
        y = para(c, label, SIDE, SX, y, SW) - 5
        c.setFillColor(HexColor("#3D7A6E"))
        c.rect(SX, y - 5, SW, 5, stroke=0, fill=1)
        c.setFillColor(white)
        c.rect(SX, y - 5, SW * frac, 5, stroke=0, fill=1)
        y -= 5 + 17

    # --- right column ---
    y = H - 36
    y = heading(c, "Key Responsibilities", RX, y) - 4
    bullets = [
        "<b>Product Management</b> \u2013 Define vision, strategy, portfolio "
        "prioritisation and squad culture for analytics streams for banking "
        "products and risk metrics. Run alignment sessions informed by empathy "
        "research, process models, data discovery &amp; analysis, proof of "
        "concepts and rapid prototyping. Draft design specs, trace matrix, "
        "RACI, release plan (project planning and budgeting).",
        "<b>People &amp; Squad Leadership</b> \u2013 Hire, onboard, coach and "
        "mentor analysts and product team members; set expectations, hold "
        "growth and performance conversations, build squad culture with "
        "shared ownership of outcomes.",
        "<b>Governance &amp; Applied AI</b> \u2013 Governance built in, not "
        "bolted on: clear decision rights, data-quality controls, model and "
        "metric lineage, audit-ready documentation defensible with regulators "
        "and internal assurance. Apply AI pragmatically \u2014 ML and "
        "automation to surface risk earlier and sharpen credit decisions, "
        "humans accountable for judgement and explainability.",
        "<b>Elicitation</b> \u2013 Groom requirement backlog of "
        "features/epics/stories by reviewing acceptance criteria (in gherkin "
        "or connextra), dependencies, estimates, criticality, sequencing, "
        "validation framework, metadata, data pipeline requisites, DoD.",
        "<b>Stakeholder Comms</b> \u2013 Insight dashboarding, solution demos, "
        "elevator pitches and workshops for governance forums, steering "
        "committees and focus groups. Liaison with managed service providers "
        "and tool vendors, reviewing SoW, license agreements and feature "
        "backlogs. Worked with Gartner, Nelson Hall, Forrester and Ovum on "
        "thought leadership &amp; industry bred innovations.",
        "<b>Kaizen</b> \u2013 Iterate continuous improvement by uncovering "
        "pain points/needs, validating scope, identifying risk mitigation. "
        "Classify feedback into functional, technical and operational buckets "
        "to find themes/patterns and map them to enhancements. Partner with "
        "Execs/Business SMEs/Operations to build a \u201cfeedback-log\u201d.",
    ]
    for b in bullets:
        y = bullet(c, b, RX, y, RW)
    y -= 6
    y = heading(c, "Employment History", RX, y) - 2
    c.setFillColor(INK)
    c.setFont(SANSB, 10.5)
    c.drawString(RX, y - 10.5, "Senior Product Owner at ANZ Bank, Melbourne")
    y -= 10.5 + 13
    c.setFont(SANSB, 8.6)
    c.drawString(RX, y, "2016 \u2014 PRESENT")
    y -= 8
    y = para(c, "Product and people leadership across commercial lending, "
                "credit risk and data platforms \u2014 owning analytics streams "
                "for banking products and risk metrics, with governance built "
                "in and applied AI used pragmatically.", SMALL, RX, y, RW) - 8
    rows = [
        ("1", "Insights on loss given default of commercial loans",
         "Set the data-product strategy and led the squad that launched "
         "integrated data products on the cloud to visualize LGD metrics "
         "\u2014 governed pipelines with "
         "quality checks and lineage, LGD risk-metric model implementation "
         "with validation, monitoring and audit-ready documentation, applied "
         "AI surfacing deteriorating exposures earlier. Saved the bank a "
         "$2 billion overlay; reduced operations effort by 60%."),
        ("2", "Loan Strategy Generator",
         "Owned the vision and roadmap to productionize the \u201cStrategy "
         "Assist\u201d platform generating loan restructure plans by scanning "
         "repayment history, loan terms, market variables and capital "
         "provisions \u2014 integrated data products, controlled pipelines, "
         "risk/capital metric implementation with explainable outputs, "
         "machine-assisted plans, humans accountable. Helped recover $200m "
         "from potential bad debt; reduced human error by 50%."),
        ("3", "HRCM \u2014 High Risk Customer Management",
         "Led HRCM automation of commercial controlled lending services at "
         "ANZ \u2014 migration to a MERN stack app, automated aggregation "
         "engine and human-centered UI, integrated customer risk data "
         "products and pipelines, regulatory-ready high-risk metrics, "
         "governance and audit trails. 60% automation; 90% improvement in "
         "risk-profile data quality."),
        ("4", "CreditLens origination \u2014 PD model program",
         "Running a program across Moody's CreditLens origination for "
         "compliance with APRA PD (probability of default) model "
         "requirements. Recent project: R model as a service for PD "
         "calculations using Docker / Plumber API; COTS customization and "
         "risk-grade integration within credit-policy guardrails; "
         "reduced credit analyst effort by 50%."),
    ]
    y = project_table(c, ["Nos", "PROJECT OVERVIEW*", "KEY ACHIEVEMENTS"],
                      rows, [30, 92, RW - 122], y) - 0
    # ANZ work products continue at top of page 2 (content grew with sync).


def page2(c):
    sidebar_bg(c, 2)
    y = H - 120
    y = side_heading(c, "Education", y) - 8
    for title, years in [
        ("PostGraduation in IT &amp; Mgmt. , XIME", "2011 \u2014 2013"),
        ("Graduation in Foreign Trade , MITSOM", "2008 \u2014 2011"),
        ("Analytics certifications, SWINBURNE", "2019 \u2014 2019"),
    ]:
        y = para(c, f"<b>{title}</b>", SIDE, SX, y, SW) - 1
        y = para(c, f"<b>{years}</b>",
                 style("sidey", fontName=SANSB, fontSize=8.4, leading=11,
                       textColor=white), SX, y, SW) - 16

    y = H - 44
    y = work_products(c, [
        "Innovative hybrid cloud loan visibility \u2014 designed a unique "
        "hybrid solution integrating GCP data warehouse "
        "with on prem UI to give 360\u00b0 visibility of loans across the "
        "entire bank while meeting regulatory policies \u2014 integrated loan "
        "data products on governed cloud pipelines with quality controls, "
        "lineage and access controls.",
        "Created a reusable customer movement app with oversight features "
        "while meeting all milestones for a regulatory project to report on "
        "high risk customers.",
        "Slashed project timelines by 4 months by replacing API based "
        "platforms with DB based products, allowing quicker data loop / "
        "feedback.",
    ], y) - 26
    c.setFillColor(INK)
    c.setFont(SANSB, 10.5)
    c.drawString(RX, y - 10.5, "Senior Consultant at Wipro Digital, Multiple Geos")
    y -= 10.5 + 13
    c.setFont(SANSB, 8.6)
    c.drawString(RX, y, "2013 \u2014 2016")
    y -= 14
    rows = [
        ("1", "Cross platform compatibility of credit card app",
         "TD Bank , Toronto",
         "Led product direction and delivered a multi platform compatible "
         "app with seamless digital customer journey across web &amp; native "
         "devices, with an Accessibility Assurance Framework \u2014 governance "
         "and assurance built into delivery."),
        ("2", "API as a service for CS app",
         "Lloyds Banking Group, London",
         "Shaped the API-as-a-service strategy and delivered a micro "
         "services oriented platform to expose features to a customer "
         "support app used by bankers \u2014 governed APIs and integrated data "
         "services with consistent contracts, versioning and controls."),
    ]
    y = project_table(c, ["Nos", "PROJECT OVERVIEW*", "CLIENT",
                          "KEY ACHIEVEMENTS"],
                      rows, [30, 92, 72, RW - 194], y)
    y = work_products(c, [
        "Rolled out an Accessibility Assurance Framework to have an "
        "inclusive/compatible UX for digital apps.",
        "Published a behavior driven use case library ( BDD) for translating "
        "user journeys to user stories for dev test ship mvp bau cycle.",
        "Integration specialist role development. Established a skillset "
        "with its own focus, courseware and a 3 leveled exam.",
        "Built CoE mentality in federated agile squads similar to \u201cING\u201d "
        "or \u201cUp\u201d bank's way of working, coaching teams into it.",
    ], y) - 22
    para(c, "*Would gladly detail more about these projects or projects not "
            "mentioned here within my current NDA confines.",
         style("nda", fontSize=9.3, leading=13, textColor=TEAL), RX, y, RW)


def main():
    c = canvas.Canvas(OUT, pagesize=A4, pageCompression=0)
    c.setTitle("Abhinav Kumar \u2014 Senior Product Owner")
    c.setAuthor("Abhinav Kumar")
    page1(c)
    c.showPage()
    page2(c)
    c.showPage()
    c.save()
    # Replace ReportLab's non-ASCII comment bytes (same length, so xref
    # offsets stay valid) to keep the file pure ASCII / UTF-8-pushable.
    data = open(OUT, "rb").read()
    fixed = bytes(b if b < 128 else 0x20 for b in data)
    assert len(fixed) == len(data)
    open(OUT, "wb").write(fixed)
    print(f"wrote {OUT} ({len(fixed)} bytes, "
          f"non-ascii={sum(1 for b in fixed if b > 127)})")


if __name__ == "__main__":
    main()
