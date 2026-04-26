"""Fill the Solution Challenge 2026 prototype template with IncidentLens content.

Keeps the template's branded top banner, replaces placeholder headings, and adds
content text/images below each heading. Slides 1 (Guidelines) and 15 (Thank You)
remain untouched.
"""
from pathlib import Path

from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN
from pptx.util import Emu, Pt

TEMPLATE = Path("/home/claude/template.pptx")
OUTPUT = Path("/home/claude/IncidentLens_Prototype.pptx")
ASSETS = Path("/home/claude/deck_assets")

# Brand colors
BLUE = RGBColor(0x1A, 0x73, 0xE8)      # Google blue
NAVY = RGBColor(0x0B, 0x1F, 0x3A)
INK = RGBColor(0x1F, 0x29, 0x37)
GREY = RGBColor(0x5F, 0x6B, 0x7A)
ACCENT = RGBColor(0xEA, 0x43, 0x35)    # Google red accent
GOLD = RGBColor(0xFB, 0xBC, 0x04)      # Google yellow
GREEN = RGBColor(0x34, 0xA8, 0x53)     # Google green
LIGHT = RGBColor(0xF1, 0xF3, 0xF4)

SLIDE_W = 9144000  # EMU
CONTENT_Y = 1500000
CONTENT_H = 3500000


def set_run(run, text, *, size=14, bold=False, color=INK, italic=False):
    run.text = text
    run.font.name = "Google Sans"
    run.font.size = Pt(size)
    run.font.bold = bold
    run.font.italic = italic
    run.font.color.rgb = color


def replace_paragraph(para, text, *, size=14, bold=False, color=INK):
    """Clear a paragraph and set a single run."""
    for r in list(para.runs):
        r._r.getparent().remove(r._r)
    run = para.add_run()
    set_run(run, text, size=size, bold=bold, color=color)


def add_textbox(slide, left, top, width, height):
    return slide.shapes.add_textbox(Emu(left), Emu(top), Emu(width), Emu(height))


def style_frame(tf, *, margin=0.15):
    tf.margin_left = Emu(int(914400 * margin))
    tf.margin_right = Emu(int(914400 * margin))
    tf.margin_top = Emu(int(914400 * margin / 2))
    tf.margin_bottom = Emu(int(914400 * margin / 2))
    tf.word_wrap = True


def add_heading_block(tf, label, heading, *, accent=BLUE):
    """First paragraph is tiny uppercase label, second is large heading."""
    tf.clear()
    p0 = tf.paragraphs[0]
    p0.space_after = Pt(2)
    r0 = p0.add_run()
    set_run(r0, label.upper(), size=10, bold=True, color=accent)
    r0.font.name = "Google Sans"

    p1 = tf.add_paragraph()
    p1.space_after = Pt(8)
    r1 = p1.add_run()
    set_run(r1, heading, size=22, bold=True, color=INK)


def add_body_para(tf, text, *, size=13, bold=False, color=INK,
                  bullet=False, space_after=4, indent=0):
    p = tf.add_paragraph()
    p.space_after = Pt(space_after)
    p.level = indent
    prefix = "•  " if bullet else ""
    r = p.add_run()
    set_run(r, f"{prefix}{text}", size=size, bold=bold, color=color)
    return p


def add_label_value(tf, label, value, *, size=13):
    p = tf.add_paragraph()
    p.space_after = Pt(2)
    r_label = p.add_run()
    set_run(r_label, f"{label}  ", size=size, bold=True, color=INK)
    r_val = p.add_run()
    set_run(r_val, value, size=size, bold=False, color=INK)


def add_rounded_card(slide, left, top, width, height, fill=LIGHT, line=None):
    shape = slide.shapes.add_shape(
        MSO_SHAPE.ROUNDED_RECTANGLE,
        Emu(left), Emu(top), Emu(width), Emu(height),
    )
    shape.fill.solid()
    shape.fill.fore_color.rgb = fill
    if line is None:
        shape.line.fill.background()
    else:
        shape.line.color.rgb = line
        shape.line.width = Pt(0.75)
    shape.shadow.inherit = False
    return shape


# -----------------------------------------------------------------------------
# Slide-by-slide fill
# -----------------------------------------------------------------------------


def find_placeholder_text(slide, substring):
    """Return the text frame shape whose text begins with substring."""
    for sh in slide.shapes:
        if sh.has_text_frame and substring.lower() in sh.text_frame.text.lower():
            return sh
    return None


def fill_slide_2(slide):
    """Team Details: team name, leader, problem statement."""
    shape = find_placeholder_text(slide, "Team Details")
    if not shape:
        return
    tf = shape.text_frame
    tf.clear()

    p0 = tf.paragraphs[0]
    p0.space_after = Pt(10)
    r = p0.add_run()
    set_run(r, "Team Details", size=20, bold=True, color=INK)

    add_label_value(tf, "a.  Team name:", "IncidentLens", size=15)
    add_label_value(tf, "b.  Team leader name:", "Harshita", size=15)

    p_ps = tf.add_paragraph()
    p_ps.space_before = Pt(8)
    p_ps.space_after = Pt(2)
    r = p_ps.add_run()
    set_run(r, "c.  Problem Statement:  ", size=15, bold=True, color=INK)
    r2 = p_ps.add_run()
    set_run(
        r2,
        "Hotels run hundreds of CCTV feeds, but no one watches them in real "
        "time. When a guest falls, a fire starts, or a medical emergency "
        "unfolds, help arrives minutes too late. Incident response is "
        "fragmented across front desk, security, and emergency services.",
        size=13, bold=False, color=INK,
    )

    p_track = tf.add_paragraph()
    p_track.space_before = Pt(6)
    r = p_track.add_run()
    set_run(
        r,
        "Track:  Rapid Crisis Response · Hospitality    ·    SDGs 3, 11, 16",
        size=12, bold=True, color=BLUE,
    )


def fill_slide_3(slide):
    """Brief about your solution."""
    shape = find_placeholder_text(slide, "Brief about your solution")
    add_heading_block(shape.text_frame, "Solution overview",
                      "What IncidentLens does", accent=BLUE)

    left = 500000
    top = 1550000
    width = SLIDE_W - 1000000

    tb = add_textbox(slide, left, top, width, 800000)
    tf = tb.text_frame
    style_frame(tf)
    tf.text = ""
    p = tf.paragraphs[0]
    r = p.add_run()
    set_run(
        r,
        "IncidentLens watches every CCTV feed with Gemini Vision and turns "
        "passive footage into live, explainable alerts. When a fall, fire, "
        "fight or medical distress is detected, staff receive a responder "
        "brief in under five seconds — with faces blurred at the edge for "
        "privacy by default.",
        size=14, color=INK,
    )

    # Three pillar cards
    pillar_top = 2500000
    pillar_h = 1250000
    pillar_w = 2650000
    gap = 200000
    first_x = int((SLIDE_W - 3 * pillar_w - 2 * gap) / 2)

    pillars = [
        ("DETECT", "8 incident types",
         "fall, fight, fire, smoke, unconscious, medical distress, intrusion, none",
         BLUE),
        ("DISPATCH", "Sub-5-second alert",
         "push to staff devices, Gemini-written responder brief, ack and resolve audit trail",
         ACCENT),
        ("DEFEND", "Privacy by default",
         "Haar-cascade face blur at the edge, zero raw frame retention, rule-gated reads",
         GOLD),
    ]
    for i, (label, title, body, color) in enumerate(pillars):
        x = first_x + i * (pillar_w + gap)
        add_rounded_card(slide, x, pillar_top, pillar_w, pillar_h, fill=LIGHT)
        tb = add_textbox(slide, x + 120000, pillar_top + 120000,
                         pillar_w - 240000, pillar_h - 240000)
        tf = tb.text_frame
        style_frame(tf, margin=0.1)
        tf.text = ""
        p = tf.paragraphs[0]
        p.space_after = Pt(4)
        r = p.add_run()
        set_run(r, label, size=10, bold=True, color=color)
        p2 = tf.add_paragraph()
        p2.space_after = Pt(6)
        r = p2.add_run()
        set_run(r, title, size=15, bold=True, color=INK)
        p3 = tf.add_paragraph()
        r = p3.add_run()
        set_run(r, body, size=11, color=GREY)


def fill_slide_4(slide):
    """Opportunities."""
    shape = find_placeholder_text(slide, "Opportunities")
    if shape is None:
        return
    tf = shape.text_frame
    tf.clear()

    p0 = tf.paragraphs[0]
    p0.space_after = Pt(8)
    r = p0.add_run()
    set_run(r, "Opportunities", size=20, bold=True, color=INK)

    items = [
        ("a.  How is it different?",
         "Existing CCTV analytics flag motion or known objects. IncidentLens "
         "uses a general-purpose vision model to reason about scenes in plain "
         "English, and returns an actionable responder brief — not just a "
         "bounding box."),
        ("b.  How does it solve the problem?",
         "It closes the watch-gap. Every camera is monitored continuously, "
         "every alert lands on staff devices in under five seconds with a "
         "Gemini-generated WHAT / WHERE / PRIORITY brief."),
        ("c.  USP",
         "Privacy-first by design (faces blurred at the edge, zero raw frame "
         "retention), explainable alerts, and a Google-native stack that "
         "scales from one hotel to a chain on Cloud Run + Firestore."),
    ]
    for head, body in items:
        p_h = tf.add_paragraph()
        p_h.space_before = Pt(6)
        p_h.space_after = Pt(2)
        r = p_h.add_run()
        set_run(r, head, size=14, bold=True, color=BLUE)

        p_b = tf.add_paragraph()
        p_b.space_after = Pt(4)
        r = p_b.add_run()
        set_run(r, body, size=12, color=INK)


def fill_slide_5(slide):
    """Features."""
    shape = find_placeholder_text(slide, "features offered")
    add_heading_block(shape.text_frame, "Feature list",
                      "What's in the box", accent=BLUE)

    features = [
        ("Multi-camera grid", "Dark control-room dashboard with live tile status."),
        ("Gemini-powered detection", "8 incident classes, structured JSON, confidence gate."),
        ("Responder brief", "Second-pass Gemini writes WHAT / WHERE / PRIORITY lines."),
        ("Realtime alerts", "Firestore streams + FCM push to staff devices."),
        ("Acknowledge + resolve", "Role-based actions with audit trail."),
        ("Privacy by default", "Face blur at the edge, zero raw frame retention."),
        ("Latency HUD", "Live detect → alert timing visible to operators."),
        ("Pluggable severity routing", "Critical, high, medium topics per team."),
    ]

    # 2 columns x 4 rows
    left_margin = 500000
    top = 1550000
    col_gap = 300000
    row_h = 750000
    col_w = int((SLIDE_W - 2 * left_margin - col_gap) / 2)

    for i, (title, body) in enumerate(features):
        col = i % 2
        row = i // 2
        x = left_margin + col * (col_w + col_gap)
        y = top + row * row_h

        # Bullet circle
        circle_size = 220000
        add_rounded_card(
            slide, x, y + 80000, circle_size, circle_size,
            fill=BLUE,
        )
        num_tb = add_textbox(slide, x, y + 80000, circle_size, circle_size)
        num_tf = num_tb.text_frame
        style_frame(num_tf, margin=0.0)
        num_tf.text = ""
        p = num_tf.paragraphs[0]
        p.alignment = PP_ALIGN.CENTER
        r = p.add_run()
        set_run(r, str(i + 1), size=12, bold=True, color=LIGHT)

        tb = add_textbox(slide, x + circle_size + 150000, y,
                         col_w - circle_size - 150000, row_h)
        tf = tb.text_frame
        style_frame(tf, margin=0.05)
        tf.text = ""
        p = tf.paragraphs[0]
        p.space_after = Pt(2)
        r = p.add_run()
        set_run(r, title, size=13, bold=True, color=INK)
        p2 = tf.add_paragraph()
        r = p2.add_run()
        set_run(r, body, size=11, color=GREY)


def fill_slide_6(slide):
    """Process flow diagram."""
    shape = find_placeholder_text(slide, "Process flow")
    add_heading_block(shape.text_frame, "Process flow",
                      "How a frame becomes a dispatched alert", accent=BLUE)

    img = ASSETS / "process_flow.png"
    pic_w = 8400000
    # pic SVG ratio 1400:720 ≈ 1.944; height = 8400000/1.944 = 4320k
    pic_h = int(pic_w * 720 / 1400)
    x = int((SLIDE_W - pic_w) / 2)
    y = 1550000
    slide.shapes.add_picture(str(img), Emu(x), Emu(y), width=Emu(pic_w), height=Emu(pic_h))


def fill_slide_7(slide):
    """Wireframes / mock diagrams."""
    shape = find_placeholder_text(slide, "Wireframes")
    add_heading_block(shape.text_frame, "Mockups",
                      "Control room dashboard & incident detail", accent=BLUE)

    # Two images side by side
    gap = 200000
    total_w = SLIDE_W - 1000000
    each_w = int((total_w - gap) / 2)
    each_h = int(each_w * 900 / 1400)
    y = 1700000
    x1 = 500000
    x2 = x1 + each_w + gap

    slide.shapes.add_picture(str(ASSETS / "dashboard_mockup.png"),
                             Emu(x1), Emu(y), width=Emu(each_w), height=Emu(each_h))
    slide.shapes.add_picture(str(ASSETS / "incident_detail_mockup.png"),
                             Emu(x2), Emu(y), width=Emu(each_w), height=Emu(each_h))

    # Captions
    cap_y = y + each_h + 60000
    cap_h = 300000
    tb1 = add_textbox(slide, x1, cap_y, each_w, cap_h)
    tf1 = tb1.text_frame
    style_frame(tf1, margin=0.05)
    tf1.text = ""
    p = tf1.paragraphs[0]
    p.alignment = PP_ALIGN.CENTER
    r = p.add_run()
    set_run(r, "Control room — live camera grid + alert sidebar", size=11, bold=True, color=GREY)

    tb2 = add_textbox(slide, x2, cap_y, each_w, cap_h)
    tf2 = tb2.text_frame
    style_frame(tf2, margin=0.05)
    tf2.text = ""
    p = tf2.paragraphs[0]
    p.alignment = PP_ALIGN.CENTER
    r = p.add_run()
    set_run(r, "Incident detail — Gemini responder brief", size=11, bold=True, color=GREY)


def fill_slide_8(slide):
    """Architecture diagram."""
    shape = find_placeholder_text(slide, "Architecture")
    add_heading_block(shape.text_frame, "Architecture",
                      "CCTV → Gemini → Firestore → Control room", accent=BLUE)

    img = ASSETS / "architecture.png"
    pic_w = 8400000
    pic_h = int(pic_w * 720 / 1400)
    x = int((SLIDE_W - pic_w) / 2)
    y = 1550000
    slide.shapes.add_picture(str(img), Emu(x), Emu(y), width=Emu(pic_w), height=Emu(pic_h))


def fill_slide_9(slide):
    """Technologies to be used."""
    shape = find_placeholder_text(slide, "Technologies")
    add_heading_block(shape.text_frame, "Tech stack",
                      "Built on the Google AI + Firebase stack", accent=BLUE)

    groups = [
        ("GOOGLE AI", BLUE, [
            ("Gemini 2.0 Flash", "Vision + structured JSON detection and responder brief."),
        ]),
        ("FIREBASE", GOLD, [
            ("Firestore", "Realtime incidents collection with rules."),
            ("Cloud Messaging", "Severity-topic push to staff devices."),
            ("Auth + Hosting", "Role-based login; Flutter Web delivery."),
        ]),
        ("APPLICATION", GREEN, [
            ("FastAPI (Python)", "Detection endpoint, alert pipeline, audit log."),
            ("Flutter Web", "Control-room dashboard — Material 3, dark."),
            ("OpenCV", "Frame sampling and edge-side face blur."),
        ]),
        ("INFRASTRUCTURE", ACCENT, [
            ("Cloud Run", "Autoscaling backend in asia-south1."),
            ("Secret Manager", "Gemini key storage — zero secrets in repo."),
            ("Cloud Build", "Container builds on push for CI."),
        ]),
    ]

    # 2x2 grid
    left = 400000
    top = 1550000
    gap = 180000
    col_w = int((SLIDE_W - 2 * left - gap) / 2)
    row_h = 1600000

    for i, (title, color, items) in enumerate(groups):
        col = i % 2
        row = i // 2
        x = left + col * (col_w + gap)
        y = top + row * (row_h + gap)

        add_rounded_card(slide, x, y, col_w, row_h, fill=LIGHT)

        tb = add_textbox(slide, x + 160000, y + 120000,
                         col_w - 320000, row_h - 240000)
        tf = tb.text_frame
        style_frame(tf, margin=0.1)
        tf.text = ""

        p = tf.paragraphs[0]
        p.space_after = Pt(6)
        r = p.add_run()
        set_run(r, title, size=11, bold=True, color=color)

        for name, desc in items:
            p_item = tf.add_paragraph()
            p_item.space_after = Pt(2)
            r = p_item.add_run()
            set_run(r, f"• {name}  ", size=11, bold=True, color=INK)
            r2 = p_item.add_run()
            set_run(r2, desc, size=11, color=GREY)


def fill_slide_10(slide):
    """Estimated implementation cost."""
    shape = find_placeholder_text(slide, "Estimated implementation cost")
    add_heading_block(shape.text_frame, "Cost · pilot deployment",
                      "Monthly cost for a 50-camera hotel", accent=BLUE)

    # Table-like cards
    rows = [
        ("Gemini 2.0 Flash",
         "~1.2M frames/month (50 cams × 3 s sampling × 8 hr active)",
         "$ 42 / mo"),
        ("Cloud Run (FastAPI)",
         "1 vCPU, 1 GiB memory, autoscale 0–4 instances",
         "$ 18 / mo"),
        ("Firestore",
         "~150 k writes/mo incidents + dashboard reads",
         "$ 6 / mo"),
        ("FCM + Hosting + Auth",
         "Within free tier for under 10k daily active staff users",
         "$ 0 / mo"),
        ("Bandwidth & misc.",
         "Logs, Cloud Build, Secret Manager",
         "$ 4 / mo"),
    ]

    left = 500000
    top = 1550000
    width = SLIDE_W - 1000000
    row_h = 560000
    label_w = int(width * 0.3)
    desc_w = int(width * 0.5)
    price_w = width - label_w - desc_w

    for i, (label, desc, price) in enumerate(rows):
        y = top + i * row_h
        add_rounded_card(
            slide, left, y + 40000, width, row_h - 80000,
            fill=LIGHT if i % 2 == 0 else RGBColor(0xE8, 0xEA, 0xED),
        )
        tb_l = add_textbox(slide, left + 200000, y + 80000,
                           label_w, row_h - 160000)
        tf_l = tb_l.text_frame
        style_frame(tf_l, margin=0.05)
        tf_l.text = ""
        p = tf_l.paragraphs[0]
        r = p.add_run()
        set_run(r, label, size=13, bold=True, color=INK)

        tb_d = add_textbox(slide, left + label_w + 200000, y + 80000,
                           desc_w, row_h - 160000)
        tf_d = tb_d.text_frame
        style_frame(tf_d, margin=0.05)
        tf_d.text = ""
        p = tf_d.paragraphs[0]
        r = p.add_run()
        set_run(r, desc, size=11, color=GREY)

        tb_p = add_textbox(slide, left + label_w + desc_w + 150000, y + 80000,
                           price_w - 150000, row_h - 160000)
        tf_p = tb_p.text_frame
        style_frame(tf_p, margin=0.05)
        tf_p.text = ""
        p = tf_p.paragraphs[0]
        p.alignment = PP_ALIGN.RIGHT
        r = p.add_run()
        set_run(r, price, size=14, bold=True, color=BLUE)

    # Total
    total_y = top + len(rows) * row_h + 40000
    add_rounded_card(slide, left, total_y, width, 360000, fill=BLUE)
    tb = add_textbox(slide, left + 250000, total_y, width - 500000, 360000)
    tf = tb.text_frame
    style_frame(tf, margin=0.05)
    tf.text = ""
    p = tf.paragraphs[0]
    r = p.add_run()
    set_run(r, "Total (estimate)", size=13, bold=True, color=LIGHT)
    r2 = p.add_run()
    set_run(r2, "   ·   roughly $ 70 / mo per 50-camera property",
            size=11, color=LIGHT)


def fill_slide_11(slide):
    """MVP snapshots."""
    shape = find_placeholder_text(slide, "Snapshots of the MVP")
    add_heading_block(shape.text_frame, "MVP screenshots",
                      "Control room in action", accent=BLUE)

    # Two images side by side - reuse mockups as placeholders, to be swapped
    # with real screenshots after Flutter build.
    gap = 200000
    total_w = SLIDE_W - 1000000
    each_w = int((total_w - gap) / 2)
    each_h = int(each_w * 900 / 1400)
    y = 1700000
    x1 = 500000
    x2 = x1 + each_w + gap

    slide.shapes.add_picture(str(ASSETS / "dashboard_mockup.png"),
                             Emu(x1), Emu(y), width=Emu(each_w), height=Emu(each_h))
    slide.shapes.add_picture(str(ASSETS / "incident_detail_mockup.png"),
                             Emu(x2), Emu(y), width=Emu(each_w), height=Emu(each_h))

    # Caption
    cap_y = y + each_h + 60000
    tb = add_textbox(slide, 500000, cap_y, SLIDE_W - 1000000, 300000)
    tf = tb.text_frame
    style_frame(tf, margin=0.05)
    tf.text = ""
    p = tf.paragraphs[0]
    p.alignment = PP_ALIGN.CENTER
    r = p.add_run()
    set_run(r, "Left — 6-camera grid with live incident tiles    ·    "
            "Right — incident detail with Gemini responder brief",
            size=11, bold=True, color=GREY)


def fill_slide_12(slide):
    """Additional details / future development."""
    shape = find_placeholder_text(slide, "Additional Details")
    add_heading_block(shape.text_frame, "Roadmap",
                      "Where IncidentLens goes next", accent=BLUE)

    items = [
        ("Phase 2 — Pilot hardening",
         "Partner with one hotel for a 4-week live pilot. "
         "Instrument false-positive rate, detect-to-dispatch latency, and "
         "staff acknowledgement patterns."),
        ("Phase 3 — Multi-camera spatial fusion",
         "Combine adjacent feeds to track incidents across zones "
         "(e.g. corridor → stairwell) and reduce duplicate alerts."),
        ("Phase 4 — On-device quantized model",
         "Ship a lightweight distilled vision model to the edge for "
         "always-on coverage when cloud connectivity degrades."),
        ("Phase 5 — Integrations",
         "PMS, access-control, insurance, and emergency-service dispatch "
         "APIs. Shared incident timeline across hotel systems."),
        ("Phase 6 — Beyond hospitality",
         "Hospitals, schools, co-living spaces, warehouses. Any setting where "
         "cameras outnumber watchers."),
    ]

    left = 500000
    top = 1550000
    width = SLIDE_W - 1000000
    row_h = 620000

    for i, (title, body) in enumerate(items):
        y = top + i * row_h

        # Step indicator
        num_size = 320000
        add_rounded_card(slide, left, y + 70000, num_size, num_size, fill=BLUE)
        num_tb = add_textbox(slide, left, y + 70000, num_size, num_size)
        tf = num_tb.text_frame
        style_frame(tf, margin=0.0)
        tf.text = ""
        p = tf.paragraphs[0]
        p.alignment = PP_ALIGN.CENTER
        r = p.add_run()
        set_run(r, str(i + 2), size=16, bold=True, color=LIGHT)

        tb = add_textbox(slide, left + num_size + 200000, y + 30000,
                         width - num_size - 200000, row_h)
        tf = tb.text_frame
        style_frame(tf, margin=0.05)
        tf.text = ""
        p = tf.paragraphs[0]
        p.space_after = Pt(2)
        r = p.add_run()
        set_run(r, title, size=14, bold=True, color=INK)
        p2 = tf.add_paragraph()
        r = p2.add_run()
        set_run(r, body, size=11, color=GREY)


def fill_slide_13(slide):
    """Links."""
    shape = find_placeholder_text(slide, "Provide links")
    if not shape:
        return
    tf = shape.text_frame
    tf.clear()

    p0 = tf.paragraphs[0]
    p0.space_after = Pt(10)
    r = p0.add_run()
    set_run(r, "Project links", size=20, bold=True, color=INK)

    links = [
        ("1.  GitHub Public Repository",
         "https://github.com/<your-user>/incident-lens"),
        ("2.  Demo Video Link (3 minutes)",
         "https://youtu.be/<your-video-id>"),
        ("3.  MVP Link",
         "https://incident-lens.web.app"),
        ("4.  Working Prototype Link",
         "https://incident-lens.web.app   (same as MVP link for Phase 1)"),
    ]

    for label, url in links:
        p_l = tf.add_paragraph()
        p_l.space_before = Pt(8)
        p_l.space_after = Pt(2)
        r = p_l.add_run()
        set_run(r, label, size=14, bold=True, color=INK)

        p_u = tf.add_paragraph()
        p_u.space_after = Pt(2)
        r = p_u.add_run()
        set_run(r, url, size=13, color=BLUE)


def main():
    prs = Presentation(str(TEMPLATE))

    slides = list(prs.slides)
    fill_slide_2(slides[1])
    fill_slide_3(slides[2])
    fill_slide_4(slides[3])
    fill_slide_5(slides[4])
    fill_slide_6(slides[5])
    fill_slide_7(slides[6])
    fill_slide_8(slides[7])
    fill_slide_9(slides[8])
    fill_slide_10(slides[9])
    fill_slide_11(slides[10])
    fill_slide_12(slides[11])
    fill_slide_13(slides[12])
    # Slide 14 stays blank, Slide 15 is the Thank You template slide.

    prs.save(str(OUTPUT))
    print(f"Wrote {OUTPUT}")


if __name__ == "__main__":
    main()
