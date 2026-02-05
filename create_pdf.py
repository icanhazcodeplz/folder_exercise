#!/usr/bin/env python3
"""Create a printable PDF with filenames in two columns for cutting out."""

from reportlab.lib.pagesizes import letter
from reportlab.lib.units import inch
from reportlab.pdfgen import canvas

# All 40 filenames
filenames = [
    "Anime Club Reading List 2025.docx",
    "Book Report - 1984.docx",
    "cat meme.jpeg",
    "Chemistry Lab Report - Titration.docx",
    "Chemistry Lewis Structures Practice.docx",
    "Chemistry Molarity Problems.docx",
    "Chemistry Periodic Table Reference.pdf",
    "College Essay Draft.docx",
    "College Visit Notes - Temple University.docx",
    "Copy of Lab Report.docx",
    "Copy of Pre-Calc Homework Week 2.docx",
    "Creative Writing Short Story.docx",
    "derp1.jpeg",
    "derp2.jpeg",
    "Extracurricular Activities List.docx",
    "Graduation Requirements Checklist.docx",
    "IMG_20200713_094858.jpg",
    "Knitting Club Meeting Agenda 10-15.docx",
    "muchderp.jpeg",
    "Personal Statement Brainstorm.docx",
    "Pre-Calc Homework Week 1.docx",
    "Pre-Calc Homework Week 2.docx",
    "Pre-Calc Notes Week 1.docx",
    "Pre-Calc Notes Week 2.docx",
    "Pre-Calc Notes Week 3.docx",
    "Pre-Calc Tutor Session Notes.docx",
    "Pre-Calc Unit Test Review.docx",
    "PXL_20260121_210642007.jpg",
    "PXL_20260121_210654437.jpg",
    "SAT Practice Test Answers.docx",
    "Screenshot 2026-02-03 at 10.00.30.png",
    "Screenshot 2026-02-03 at 10.04.56.png",
    "Senior Year Schedule Screenshot.png",
    "To Kill a Mockingbird Essay Draft 2.docx",
    "To Kill a Mockingbird Essay Final.docx",
    "To Kill a Mockingbird Essay First Draft.docx",
    "Untitled document (1).txt",
    "Untitled document.txt",
    "Vocab Quiz Study Guide.docx",
    "Wrestling Match Schedule Fall 2026.docx",
]

# Page setup
page_width, page_height = letter  # 8.5 x 11 inches
margin = 0.4 * inch
usable_width = page_width - 2 * margin
usable_height = page_height - 2 * margin

# Grid setup: 2 columns, 20 rows
cols = 2
rows = 20
cell_width = usable_width / cols
cell_height = usable_height / rows

# Create PDF
output_path = "school_files_cutouts.pdf"
c = canvas.Canvas(output_path, pagesize=letter)

# Draw grid and filenames
for i, filename in enumerate(filenames):
    col = i // rows  # 0 for first 20, 1 for next 20
    row = i % rows

    # Calculate cell position (from top-left)
    x = margin + col * cell_width
    y = page_height - margin - (row + 1) * cell_height

    # Draw cell border (dashed lines for cutting)
    c.setDash(3, 3)
    c.setStrokeColorRGB(0.7, 0.7, 0.7)
    c.rect(x, y, cell_width, cell_height)

    # Draw filename text (centered in cell)
    c.setDash()  # Reset to solid
    c.setFillColorRGB(0, 0, 0)

    # Adjust font size to fit
    font_size = 9
    c.setFont("Helvetica", font_size)

    # Center text in cell
    text_width = c.stringWidth(filename, "Helvetica", font_size)

    # If text is too wide, shrink font
    while text_width > cell_width - 10 and font_size > 5:
        font_size -= 0.5
        c.setFont("Helvetica", font_size)
        text_width = c.stringWidth(filename, "Helvetica", font_size)

    text_x = x + (cell_width - text_width) / 2
    text_y = y + (cell_height - font_size) / 2

    c.drawString(text_x, text_y, filename)

c.save()
print(f"Created: {output_path}")
