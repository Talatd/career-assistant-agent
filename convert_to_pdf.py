from fpdf import FPDF
import os

class MarkdownPDF(FPDF):
    def header(self):
        self.set_font('Arial', 'B', 12)
        self.cell(0, 10, 'Career Assistant AI Agent - Project Report', 0, 1, 'C')
        self.ln(5)

    def footer(self):
        self.set_y(-15)
        self.set_font('Arial', 'I', 8)
        self.cell(0, 10, f'Page {self.page_no()}', 0, 0, 'C')

def convert_md_to_pdf(md_path, pdf_path):
    pdf = MarkdownPDF()
    pdf.add_page()
    pdf.set_font("Arial", size=11)
    
    if not os.path.exists(md_path):
        print(f"Error: {md_path} not found.")
        return

    with open(md_path, 'r', encoding='utf-8') as f:
        lines = f.readlines()

    for line in lines:
        line = line.strip()
        # Clean special chars that Arial can't handle
        line = line.replace('⚠️', '[ALERT]')
        
        if not line:
            pdf.ln(5)
            continue
        
        # Headers
        if line.startswith('# '):
            pdf.set_font("Arial", 'B', 16)
            pdf.cell(0, 10, line[2:].encode('latin-1', 'replace').decode('latin-1'), ln=True)
            pdf.set_font("Arial", size=11)
        elif line.startswith('## '):
            pdf.ln(2)
            pdf.set_font("Arial", 'B', 14)
            pdf.cell(0, 10, line[3:].encode('latin-1', 'replace').decode('latin-1'), ln=True)
            pdf.set_font("Arial", size=11)
        elif line.startswith('### '):
            pdf.ln(1)
            pdf.set_font("Arial", 'B', 12)
            pdf.cell(0, 10, line[4:].encode('latin-1', 'replace').decode('latin-1'), ln=True)
            pdf.set_font("Arial", size=11)
        # Bullet points
        elif line.startswith('- ') or line.startswith('* '):
            pdf.set_x(15)
            clean_line = line[2:].encode('latin-1', 'replace').decode('latin-1')
            pdf.multi_cell(0, 7, f'- {clean_line}')
        # Normal text
        else:
            clean_line = line.encode('latin-1', 'replace').decode('latin-1')
            pdf.multi_cell(0, 7, clean_line)


    pdf.output(pdf_path)
    print(f"Successfully created {pdf_path}")

if __name__ == "__main__":
    report_md = "REPORT.md"
    report_pdf = "REPORT.pdf"
    convert_md_to_pdf(report_md, report_pdf)
