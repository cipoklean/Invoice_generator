from reportlab.lib.pagesizes import letter
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
from reportlab.lib.enums import TA_CENTER, TA_RIGHT, TA_LEFT
from datetime import datetime
import random

print("Welcome to Invoice Generator!")

your_name = "Aghazie David Uzoma"
your_email = "aghaziedavid@gmail.com"
your_phone = "+234 704 569 1854"
your_title = "Junior Python Developer"

client_name = input("Enter client name: ")
client_email = input("Enter client email: ")

invoice_number = f"INV-{random.randint(1000, 9999)}"
date = datetime.now().strftime("%B %d, %Y")

print(f"\nInvoice #{invoice_number} created for {client_name}!")

services = []
while True:
    print("\nAdd a service:")
    description = input("Service description: ")
    quantity = int(input("Quantity: "))
    rate = float(input("Rate (USD): "))
    amount = quantity*rate
    services.append([description,quantity, f"${rate:.2f}", f"${amount:.2f}"])
    
    another = input("\nAdd another service? (yes/no): ")
    if another.lower() != 'yes':
        break

total = sum(float(s[3].replace('$', '')) for s in services)
print(f"\nTotal: ${total:.2f}")

def generate_invoice():
    filename = f"Invoice_{invoice_number}_{client_name.replace(' ', '_')}.pdf"

    doc = SimpleDocTemplate(filename, pagesize=letter,
                            rightMargin=0.75*inch, leftMargin=0.75*inch,
                            topMargin=0.75*inch, bottomMargin=0.75*inch)
    
    BLUE = colors.HexColor("#1F3864")
    LIGHT_BLUE = colors.HexColor("#2E75B6")
    GRAY = colors.HexColor("#555555")

    story = []

    story.append(Paragraph("INVOICE", ParagraphStyle("title", fontSize=28,
                                                     textColor=BLUE, fontName="Helvetica-Bold", alignment=TA_CENTER, spaceAfter=16)))
    story.append(Paragraph(your_title, ParagraphStyle("sub", fontSize=12,
                           textColor=LIGHT_BLUE, alignment=TA_CENTER, spaceAfter=4)))
    story.append(Paragraph(f"{your_email} | {your_phone}",
                           ParagraphStyle("contact", fontSize=10, textColor=GRAY,
                                          alignment=TA_CENTER, spaceAfter=16)))
    
    details_data = [
        ["Invoice Number:", invoice_number, "Date:", date],
        ["Billed To:", client_name, "Email:", client_email],
    ]
    details_table = Table(details_data, colWidths=[1.5*inch, 2.5*inch, 1*inch,2.5*inch])
    details_table.setStyle(TableStyle([
        ('FONTNAME', (0,0), (0,1), 'Helvetica-Bold'),
        ('FONTNAME', (2,0), (2,-1), 'Helvetica-Bold'),
        ('TEXTCOLOR', (0,0), (-1,-1), colors.HexColor("#333333")),
        ('FONTSIZE', (0,0), (-1,-1), 10),
        ('BOTTOMPADDING', (0,0), (-1,-1), 8),
    ]))
    story.append(details_table)
    story.append(Spacer(1,16))

    table_data = [['Description', 'Qty', 'Rate', 'Amount']]
    for service in services:
        table_data.append(service)
    table_data.append(["", "", "TOTAL", f"${total:.2f}"])

    services_table = Table(table_data, colWidths=[4*inch, 0.75*inch, 1.25*inch, 1.5*inch])
    services_table.setStyle(TableStyle([
        
        ('BACKGROUND', (0,0), (-1,0), BLUE),
        ('TEXTCOLOR', (0,0), (-1,0), colors.white),
        ('FONTNAME', (0,0), (-1,0), 'Helvetica-Bold'),
        ('FONTSIZE', (0,0), (-1,0), 11),
        ('ALIGN', (0,0), (-1,-1), 'CENTER'),
        ('ALIGN', (0,0), (0,-1), 'LEFT'),
        # Body rows
        ('FONTSIZE', (0,1), (-1,-1), 10),
        ('ROWBACKGROUNDS', (0,1), (-1,-2), 
         [colors.HexColor("#F4F4F4"), colors.white]),
        ('GRID', (0,0), (-1,-2), 0.5, colors.HexColor("#CCCCCC")),
        # Total row
        ('FONTNAME', (0,-1), (-1,-1), 'Helvetica-Bold'),
        ('FONTSIZE', (0,-1), (-1,-1), 12),
        ('TEXTCOLOR', (2,-1), (-1,-1), BLUE),
        ('LINEABOVE', (0,-1), (-1,-1), 1.5, BLUE),
        ('BOTTOMPADDING', (0,0), (-1,-1), 8),
        ('TOPPADDING', (0,0), (-1,-1), 8),
    ]))
    story.append(services_table)
    story.append(Spacer(1, 24))

    story.append(Paragraph("Thank you for your business!", 
                ParagraphStyle("footer", fontSize=11, textColor=BLUE,
                fontName="Helvetica-Bold", alignment=TA_CENTER, spaceAfter=4)))
    story.append(Paragraph("Payment due within 7 days of invoice date.", 
                ParagraphStyle("due", fontSize=10, textColor=GRAY, alignment=TA_CENTER)))

    doc.build(story)
    print(f"\n✅ Invoice saved as: {filename}")

generate_invoice()
















