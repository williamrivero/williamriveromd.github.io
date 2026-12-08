"""Two typewritten sample lab reports for a made-up patient (Dec 8 2026 explainer): Sep 15 and Dec 1 2026. Usage: make_sample_reports.py OUTDIR"""
import sys; OUT = sys.argv[1]
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
def make(path, date, vals):
    c = canvas.Canvas(path, pagesize=A4); W, H = A4; y = H - 60
    c.setFont('Helvetica-Bold', 14); c.drawString(50, y, 'SAMPLE DIAGNOSTIC LABORATORY (fictional)'); y -= 18
    c.setFont('Helvetica', 9); c.drawString(50, y, 'Sample report for a teaching video. Not a real patient.'); y -= 26
    c.setFont('Helvetica', 10)
    for l in ['Patient Name: DELA CRUZ, JUAN (SAMPLE)', 'Age/Sex: 62 / Male', f'Date Collected: {date}', 'Requesting Physician: (sample)']:
        c.drawString(50, y, l); y -= 15
    y -= 10; c.setFont('Helvetica-Bold', 10)
    for x, t in [(50, 'TEST'), (250, 'RESULT'), (330, 'UNIT'), (420, 'REFERENCE RANGE')]: c.drawString(x, y, t)
    y -= 16; c.setFont('Helvetica', 10)
    for name, v, u, r in vals:
        for x, t in [(50, name), (250, v), (330, u), (420, r)]: c.drawString(x, y, t)
        y -= 15
    c.save()
A = [('Creatinine','2.3','mg/dL','0.67 - 1.17'),('Blood Urea Nitrogen','38','mg/dL','7 - 20'),('Sodium','138','mmol/L','135 - 145'),('Potassium','5.4','mmol/L','3.5 - 5.1'),
     ('Phosphorus','5.1','mg/dL','2.5 - 4.5'),('Calcium','8.8','mg/dL','8.4 - 10.2'),('Hemoglobin','10.6','g/dL','13.5 - 17.5'),('HbA1c','7.6','%','4.0 - 5.6'),('Uric Acid','7.9','mg/dL','3.4 - 7.0')]
B = [('Creatinine','2.0','mg/dL','0.67 - 1.17'),('Blood Urea Nitrogen','31','mg/dL','7 - 20'),('Sodium','139','mmol/L','135 - 145'),('Potassium','4.8','mmol/L','3.5 - 5.1'),
     ('Phosphorus','4.4','mg/dL','2.5 - 4.5'),('Calcium','9.0','mg/dL','8.4 - 10.2'),('Hemoglobin','11.2','g/dL','13.5 - 17.5'),('HbA1c','7.1','%','4.0 - 5.6'),('Uric Acid','7.2','mg/dL','3.4 - 7.0')]
make(OUT + '/report-sep.pdf', 'September 15, 2026', A); make(OUT + '/report-dec.pdf', 'December 1, 2026', B)
