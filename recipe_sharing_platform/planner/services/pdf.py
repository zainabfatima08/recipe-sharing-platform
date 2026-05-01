from reportlab.pdfgen import canvas

def extract_shopping_list(data):
    c = canvas.Canvas("shopping_list.pdf")
    y = 800

    c.drawString(200, y, "Shopping List")
    y -= 40

    for item, qty in data.items():
        c.drawString(100, y, f"{item}: {qty}")
        y-= 20

    c.save()