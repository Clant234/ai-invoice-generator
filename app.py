from flask import Flask, render_template, request, jsonify
from fpdf import FPDF

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/download', methods=['POST'])
def download():
    data = request.json
    pdf = FPDF()
    pdf.add_page()
    pdf.set_font("Arial", "B", 22)
    pdf.cell(0, 12, "INVOICE", ln=True, align="C")
    pdf.set_font("Arial", "", 12)
    pdf.cell(0, 8, f"From: {data.get('from_name','')}", ln=True)
    pdf.cell(0, 8, f"To: {data.get('to_name','')}", ln=True)
    pdf.cell(0, 8, f"Invoice #: {data.get('invoice_no','001')}  Date: {data.get('date','')}", ln=True)
    pdf.ln(5)
    pdf.set_font("Arial", "B", 12)
    pdf.cell(80, 10, "Item", border=1)
    pdf.cell(30, 10, "Qty", border=1)
    pdf.cell(40, 10, "Price", border=1)
    pdf.cell(40, 10, "Total", border=1, ln=True)
    pdf.set_font("Arial", "", 12)
    total = 0
    for item in data.get('items', []):
        qty = float(item.get('qty', 0) or 0)
        price = float(item.get('price', 0) or 0)
        line = qty * price
        total += line
        pdf.cell(80, 10, item.get('name',''), border=1)
        pdf.cell(30, 10, str(qty), border=1)
        pdf.cell(40, 10, f"${price:.2f}", border=1)
        pdf.cell(40, 10, f"${line:.2f}", border=1, ln=True)
    pdf.ln(5)
    pdf.set_font("Arial", "B", 14)
    pdf.cell(0, 10, f"TOTAL: ${total:.2f}", ln=True, align="R")
    pdf.cell(0, 10, f"Thank you for your business! - {data.get('from_name','')}", ln=True)
    out = bytes(pdf.output())
    return (out, 200, {'Content-Type': 'application/pdf', 'Content-Disposition': 'attachment; filename=invoice.pdf'})

if __name__ == '__main__':
    app.run(debug=True)