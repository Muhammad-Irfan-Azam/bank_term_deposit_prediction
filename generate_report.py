#=====================================================================
# Title     : Bank Marketing Summary PDF Report
# Script    : generate_report.py
# Author    : Muhammad Irfan Azam
# Created   : 30 September 2025
# License   : © 2025 Muhammad Irfan Azam. All rights reserved.
# Note      : This script is protected by copyright law.
#             Do not redistribute, modify, or sell without permission.
#
# Documentation / Changes:
#
#=====================================================================

from reportlab.lib.pagesizes import A4
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, Image
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet

# Create the PDF
doc = SimpleDocTemplate("bank_marketing_summary.pdf", pagesize=A4)
styles = getSampleStyleSheet()
elements = []

# Title Page
title = Paragraph("<b>📊 Bank Marketing Prediction Project</b>", styles['Title'])
author = Paragraph("Author: Muhammad Irfan Bin Azam", styles['Normal'])
goal = Paragraph("Goal: Predict whether a client will subscribe to a term deposit.", styles['Normal'])

elements += [title, Spacer(1, 20), author, goal, Spacer(1, 40)]

# Section 1: Objective
elements.append(Paragraph("<b>🎯 Objective</b>", styles['Heading2']))
elements.append(Paragraph(
    "This project uses the UCI Bank Marketing dataset to build predictive models that "
    "determine whether a customer will subscribe to a term deposit, based on socio-economic "
    "and campaign-related features.", styles['Normal']))
elements.append(Spacer(1, 20))

# Section 2: Dataset
elements.append(Paragraph("<b>📂 Dataset</b>", styles['Heading2']))
elements.append(Paragraph(
    "Dataset: bank-full.csv from UCI Bank Marketing Dataset.<br/>"
    "Entries: 45,211 | Features: 16 input columns + 1 target column (y)", styles['Normal']))
elements.append(Spacer(1, 20))

# Section 3: Models
elements.append(Paragraph("<b>🤖 Models Used</b>", styles['Heading2']))
elements.append(Paragraph(
    "- Logistic Regression (baseline)<br/>"
    "- Random Forest (ensemble method)<br/>"
    "The Random Forest performed better on precision, recall, and F1-score.", styles['Normal']))
elements.append(Spacer(1, 20))

# Section 4: Key Metrics Table
elements.append(Paragraph("<b>📈 Key Metrics</b>", styles['Heading2']))

data = [
    ["Model", "Accuracy", "Precision (Yes)", "Recall (Yes)", "F1 (Yes)"],
    ["Logistic Regression", "~85%", "Lower", "Lower", "Lower"],
    ["Random Forest", "~89%", "Better", "Better", "Better"]
]

table = Table(data, colWidths=[120, 80, 100, 100, 80])
table.setStyle(TableStyle([
    ('BACKGROUND', (0, 0), (-1, 0), colors.lightblue),
    ('TEXTCOLOR', (0, 0), (-1, 0), colors.black),
    ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
    ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
    ('FONTSIZE', (0, 0), (-1, -1), 10),
    ('GRID', (0, 0), (-1, -1), 0.5, colors.grey),
]))
elements.append(table)
elements.append(Spacer(1, 30))

# Section 5: Insights
elements.append(Paragraph("<b>💡 Insights</b>", styles['Heading2']))
elements.append(Paragraph(
    "- <b>Duration</b> of call was the strongest predictor (>0.25 importance).<br/>"
    "- <b>Balance</b> also showed significant impact (>0.10).<br/>"
    "- Education, marital status, and loan had lower influence.<br/>"
    "- Overall, Random Forest was more effective than Logistic Regression.", styles['Normal']))
elements.append(Spacer(1, 20))

# Section 6: Feature Importance Chart
elements.append(Paragraph("<b>📊 Feature Importance</b>", styles['Heading2']))
elements.append(Paragraph("The chart below shows the top 10 most important features from the Random Forest model.", styles['Normal']))
elements.append(Spacer(1, 10))

# Add the feature importance image (make sure path is correct)
img = Image("outputs/charts/feature_importance.png", width=400, height=300)
elements.append(img)
elements.append(Spacer(1, 20))

# Save PDF
doc.build(elements)

print("✅ PDF Generated: bank_marketing_summary.pdf")
