import sys

from fpdf import FPDF


def main():
    if len(sys.argv) != 2:
        sys.exit("Usage: python shirtificate.py name")
    pdf = FPDF()
    pdf.add_page()
    pdf.set_font("helvetica", size=36)
    pdf.cell(0, 30, "CS50 Shirtificate", align="C", new_x="LMARGIN", new_y="NEXT")
    pdf.image("shirtificate.png", x=10, y=55, w=190)
    pdf.set_text_color(255, 255, 255)
    pdf.set_font("helvetica", size=24)
    # Place the recipient's name over the shirt image.
    pdf.text(x=48, y=145, text=f"{sys.argv[1]} took CS50")
    pdf.output("shirtificate.pdf")


if __name__ == "__main__":
    main()