import sys
import subprocess

try:
    from fpdf import FPDF
except ImportError:
    subprocess.check_call([sys.executable, "-m", "pip", "install", "fpdf"])
    from fpdf import FPDF

class PDF(FPDF):
    def header(self):
        self.set_font('Arial', 'B', 24)
        self.cell(0, 10, 'Don Aju', 0, 1, 'C')
        self.set_font('Arial', 'I', 14)
        self.cell(0, 10, 'Web Developer & Computer Science Student', 0, 1, 'C')
        self.ln(5)

    def footer(self):
        self.set_y(-15)
        self.set_font('Arial', 'I', 8)
        self.cell(0, 10, 'Page ' + str(self.page_no()), 0, 0, 'C')

    def chapter_title(self, title):
        self.set_font('Arial', 'B', 16)
        self.set_fill_color(200, 220, 255)
        self.cell(0, 10, title, 0, 1, 'L', 1)
        self.ln(4)

    def chapter_body(self, body):
        self.set_font('Arial', '', 12)
        self.multi_cell(0, 6, body)
        self.ln()

pdf = PDF()
pdf.add_page()

pdf.set_font('Arial', '', 12)
pdf.cell(0, 6, 'Email: Open to opportunities', 0, 1)
pdf.cell(0, 6, 'LinkedIn: linkedin.com/in/don-aju-aa7a2737b', 0, 1)
pdf.cell(0, 6, 'GitHub: github.com/DonAju-26', 0, 1)
pdf.ln(10)

pdf.chapter_title('Profile Summary')
text1 = ("I am a first-year Computer Science student at Vimal Jyothi Engineering College with a strong passion "
         "for web development and emerging technologies. Always design-minded and curious, I enjoy turning ideas "
         "into sharp, high-energy digital experiences with code. My focus is on building structured HTML layouts, "
         "utilizing CSS for strong visual identity, and integrating modern JavaScript for dynamic page behaviors.")
pdf.chapter_body(text1)

pdf.chapter_title('Core Skills')
text2 = ("- HTML & CSS (88%): Building structured, responsive layouts with bold visual styling.\n"
         "- JavaScript (76%): Adding interaction, motion, and dynamic page behavior.\n"
         "- UI Design Sense (81%): Exploring modern layouts, clean typography, and color contrast.\n"
         "- Problem Solving (73%): Learning by building, debugging, and refining iterations.")
pdf.chapter_body(text2)

pdf.chapter_title('Education')
text3 = ("Vimal Jyothi Engineering College\n"
         "Computer Science Student\n"
         "Focused on growing as a developer and creating work that feels polished and responsive across all screen sizes.")
pdf.chapter_body(text3)

pdf.chapter_title('Working Style & Focus')
text4 = ("I build interfaces that feel energetic and memorable. I care deeply about clear layouts and strong "
         "presentation, applying a simple but effective method: build, review, improve, and repeat until the "
         "final result is sharp and complete.")
pdf.chapter_body(text4)

pdf.output('Don_Aju_Resume.pdf')
print("Successfully created Don_Aju_Resume.pdf")
