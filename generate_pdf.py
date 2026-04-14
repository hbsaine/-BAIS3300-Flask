from fpdf import FPDF
import os

SCREENSHOTS = [
    ("01_pip_freeze.png",       "Screenshot 1: pip freeze showing Flask dependencies"),
    ("02_hello_world.png",      "Screenshot 2: Hello World running on localhost:5002"),
    ("03_basic_styled.png",     "Screenshot 3: Basic styled page with custom background (#FAFAFA)"),
    ("04_bootstrap_home.png",   "Screenshot 4: Bootstrap styled home page"),
    ("05_bootstrap_about.png",  "Screenshot 5: Bootstrap styled about page"),
    ("06_full_width_menu.png",  "Screenshot 6: Full-width navigation menu"),
    ("07_hamburger_menu.png",   "Screenshot 7: Responsive hamburger menu (mobile view)"),
]

DESKTOP = os.path.expanduser("~/Desktop")
OUTPUT  = os.path.expanduser("~/Desktop/BAIS3300-Flask/BAIS3300_Flask_Assignment_Habib_Saine.pdf")

class PDF(FPDF):
    def footer(self):
        self.set_y(-15)
        self.set_font("Helvetica", "I", 9)
        self.set_text_color(120, 120, 120)
        self.cell(0, 10, f"Page {self.page_no()}", align="C")

pdf = PDF()
pdf.set_auto_page_break(auto=True, margin=20)

# ── Title page ──────────────────────────────────────────────────────────────
pdf.add_page()
pdf.set_font("Helvetica", "B", 28)
pdf.set_text_color(30, 30, 30)
pdf.ln(60)
pdf.cell(0, 14, "BAIS3300 Flask Assignment", align="C", new_x="LMARGIN", new_y="NEXT")
pdf.ln(10)
pdf.set_font("Helvetica", "", 18)
pdf.set_text_color(60, 60, 60)
pdf.cell(0, 10, "Habib Saine & Sumika Thapa", align="C", new_x="LMARGIN", new_y="NEXT")
pdf.ln(6)
pdf.set_font("Helvetica", "I", 13)
pdf.set_text_color(100, 100, 100)
pdf.cell(0, 10, "April 14, 2026", align="C", new_x="LMARGIN", new_y="NEXT")

# ── Screenshot pages ─────────────────────────────────────────────────────────
for filename, caption in SCREENSHOTS:
    img_path = os.path.join(DESKTOP, filename)
    if not os.path.exists(img_path):
        print(f"WARNING: {img_path} not found, skipping.")
        continue

    pdf.add_page()

    # Caption header
    pdf.set_font("Helvetica", "B", 11)
    pdf.set_text_color(30, 30, 30)
    pdf.ln(4)
    pdf.cell(0, 8, caption, align="C", new_x="LMARGIN", new_y="NEXT")
    pdf.ln(4)

    # Image — fit within usable area (190 wide, ~230 tall)
    usable_w = pdf.w - pdf.l_margin - pdf.r_margin
    usable_h = pdf.h - pdf.t_margin - pdf.b_margin - 30  # leave room for caption
    pdf.image(img_path, x=pdf.l_margin, w=usable_w, h=usable_h, keep_aspect_ratio=True)

pdf.output(OUTPUT)
print(f"PDF saved to: {OUTPUT}")
