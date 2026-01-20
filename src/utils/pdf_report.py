from fpdf import FPDF

def generate_pdf_report(path, data):

    pdf = FPDF()
    pdf.add_page()
    pdf.set_font("Arial", size=14)

    pdf.cell(0, 10, txt="Worker Safety Report", ln=True, align="C")
    pdf.ln(8)

    pdf.set_font("Arial", size=12)

    # Replace Unicode ₹ with "Rs."
    pdf.cell(0, 8, f"Entry Score: {data['entry_score']}", ln=True)
    pdf.cell(0, 8, f"Exit Score: {data['exit_score']}", ln=True)
    pdf.cell(0, 8, f"Average Score: {data['average_score']}", ln=True)
    pdf.cell(0, 8, f"Final Wage: Rs. {data['final_wage']}", ln=True)
    pdf.ln(6)

    # Present items
    pdf.set_font("Arial", size=12, style="B")
    pdf.cell(0, 8, "Present Items:", ln=True)
    pdf.set_font("Arial", size=12)
    for item in data["present_items"]:
        pdf.cell(0, 8, f"- {item}", ln=True)

    pdf.ln(4)

    # Missing items
    pdf.set_font("Arial", size=12, style="B")
    pdf.cell(0, 8, "Missing Items:", ln=True)
    pdf.set_font("Arial", size=12)
    for item in data["missing_items"]:
        pdf.cell(0, 8, f"- {item}", ln=True)

    pdf.ln(4)

    # Violations
    pdf.set_font("Arial", size=12, style="B")
    pdf.cell(0, 8, "Violations:", ln=True)
    pdf.set_font("Arial", size=12)
    for item in data["violations"]:
        pdf.cell(0, 8, f"- {item}", ln=True)

    pdf.ln(4)

    # Environment
    pdf.set_font("Arial", size=12, style="B")
    pdf.cell(0, 8, "Environment Objects:", ln=True)
    pdf.set_font("Arial", size=12)
    for item in data["environment"]:
        pdf.cell(0, 8, f"- {item}", ln=True)

    pdf.output(path)
