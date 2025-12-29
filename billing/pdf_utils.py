from reportlab.platypus import SimpleDocTemplate, Paragraph, Table as PdfTable
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.pagesizes import A4


def generate_bill_pdf(bill, order_items, file_path):
    styles = getSampleStyleSheet()
    doc = SimpleDocTemplate(file_path, pagesize=A4)
    elements = []

    elements.append(
        Paragraph(
            f"Bill for Table {bill.table.table_number}",
            styles['Title']
        )
    )

    data = [['Item', 'Qty', 'Price']]
    for item in order_items:
        data.append([
            item.menu_item.name,
            item.quantity,
            str(item.menu_item.price),
        ])

    elements.append(PdfTable(data))

    elements.append(Paragraph(f"Total: {bill.total_amount}", styles['Normal']))
    elements.append(Paragraph(f"Tax: {bill.tax_percent}%", styles['Normal']))
    elements.append(Paragraph(f"Final Amount: {bill.final_amount()}", styles['Normal']))

    doc.build(elements)
