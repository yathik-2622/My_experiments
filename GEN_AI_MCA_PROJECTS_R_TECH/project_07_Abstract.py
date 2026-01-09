# # from reportlab.lib.pagesizes import A4
# # from reportlab.lib import colors
# # from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
# # from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
# # from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY

# # def generate_project_review_pdf(filename="Project07_Review0_Submission.pdf"):
# #     """
# #     Generates a professionally formatted PDF for the Project 07 Review 0 submission.
# #     """
# #     doc = SimpleDocTemplate(filename, pagesize=A4,
# #                             rightMargin=50,
# #                             leftMargin=50,
# #                             topMargin=50,
# #                             bottomMargin=50)

# #     styles = getSampleStyleSheet()

# #     # --- Custom Styles for a 'Premium' Look ---

# #     # Main Title Style (e.g., Department Header)
# #     styles.add(ParagraphStyle(name='MainTitle', alignment=TA_CENTER, fontSize=16,
# #                               fontName='Helvetica-Bold', spaceAfter=12,
# #                               textColor=colors.darkblue))
    
# #     # Project Title Style
# #     styles.add(ParagraphStyle(name='ProjectTitle', alignment=TA_CENTER, fontSize=20,
# #                               fontName='Helvetica-Bold', spaceBefore=18, spaceAfter=24,
# #                               textColor=colors.black))
    
# #     # Section Header Style (1. Title, 2. Abstract)
# #     styles.add(ParagraphStyle(name='SectionHeader', alignment=TA_JUSTIFY, fontSize=14,
# #                               fontName='Helvetica-Bold', spaceBefore=18, spaceAfter=6,
# #                               textColor=colors.darkred))

# #     # Abstract Body Style (Justified)
# #     styles.add(ParagraphStyle(name='AbstractBody', alignment=TA_JUSTIFY, fontSize=11,
# #                               fontName='Helvetica', spaceAfter=10))

# #     # Guardrails/Safety Protocol Style (Indented/Highlighted)
# #     styles.add(ParagraphStyle(name='Guardrails', alignment=TA_JUSTIFY, fontSize=11,
# #                               fontName='Helvetica-Oblique', leftIndent=20, rightIndent=20,
# #                               spaceBefore=10, spaceAfter=10, textColor=colors.gray))

# #     # --- Document Content ---
# #     Story = []

# #     # 1. Header
# #     Story.append(Paragraph("Review 0: Project Abstract Submission", styles['MainTitle']))
# #     Story.append(Paragraph("Department of Computer Applications | Academic Year 2025-2026", styles['MainTitle']))
# #     Story.append(Spacer(0, 20))
    
# #     # 2. Project Contents List
# #     Story.append(Paragraph("<u>**Project Contents:**</u>", styles['AbstractBody']))
# #     contents_data = [
# #         ['1.', 'Project Title'],
# #         ['2.', 'Project Abstract'],
# #     ]
# #     contents_table = Table(contents_data, colWidths=[20, 400])
# #     contents_table.setStyle(TableStyle([
# #         ('ALIGN', (0,0), (-1,-1), 'LEFT'),
# #         ('FONTNAME', (0,0), (-1,-1), 'Helvetica'),
# #         ('TEXTCOLOR', (0,0), (-1,-1), colors.darkslategray),
# #         ('LEFTPADDING', (0,0), (-1,-1), 0),
# #     ]))
# #     Story.append(contents_table)
# #     Story.append(Spacer(0, 12))
    
# #     # 3. Project Title
# #     Story.append(Paragraph("1. Project Title", styles['SectionHeader']))
# #     Story.append(Paragraph("PROJECT 07: AI CODE DEBUGGER & REVIEWER", styles['ProjectTitle']))
    
# #     # 4. Abstract
# #     Story.append(Paragraph("2. Abstract", styles['SectionHeader']))
    
# #     # Detailed Abstract Content
# #     abstract_text = [
# #         ("<b>Problem Context:</b> Novice developers and students frequently encounter significant hurdles when trying to interpret complex compiler error messages or identify logical bugs within their programs. This lack of immediate understanding often leads to stalled progress and inefficient learning cycles."),
        
# #         ("<b>Proposed Solution:</b> The **AI Code Debugger & Reviewer** is designed as an intelligent technical assistant to bridge this gap. The system functions by accepting a snippet of buggy code provided by the user as input. Utilizing advanced Large Language Model (LLM) capabilities, the system analyzes the syntax and logic of the submission."),
        
# #         ("<b>Key Features & Output:</b> Upon analysis, the system generates a comprehensive three-part output: a clear error explanation, a fully corrected code block, and strategic tips and recommendations to avoid similar issues in the future and improve coding style."),
# #     ]
    
# #     for text in abstract_text:
# #         Story.append(Paragraph(text, styles['AbstractBody']))

# #     # Guardrails (Highlighted Section)
# #     guardrail_text = "<b>Safety & Compliance (Guardrails):</b> The model is strictly restricted to analyzing code only and will refuse to generate malware, malicious scripts, or non-technical content, ensuring it remains a focused educational tool."
# #     Story.append(Paragraph(guardrail_text, styles['Guardrails']))

# #     # Date of Review (Aligned Right)
# #     styles.add(ParagraphStyle(name='DateFooter', alignment=TA_CENTER, fontSize=11,
# #                               fontName='Helvetica', spaceBefore=40))
# #     Story.append(Paragraph("<b>Date of Review:</b> 05-12-2025 (Friday)", styles['DateFooter']))
    
# #     # Build the document
# #     doc.build(Story)
# #     print(f"Successfully generated PDF: {filename}")

# # if __name__ == '__main__':
# #     generate_project_review_pdf()





# # from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
# # from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
# # from reportlab.lib.units import inch
# # from reportlab.lib import colors
# # from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY, TA_RIGHT

# # # --- 1. SETUP AND STYLES ---

# # PDF_FILENAME = "Project_07_Contents.pdf"
# # HEADER_COLOR = colors.darkblue
# # TITLE_COLOR = colors.darkred

# # # Get standard styles and create custom styles
# # styles = getSampleStyleSheet()
# # styles.add(ParagraphStyle(name='TitleStyle',
# #                          fontName='Helvetica-Bold',
# #                          fontSize=18,
# #                          textColor=TITLE_COLOR,
# #                          alignment=TA_CENTER,
# #                          spaceAfter=18))

# # styles.add(ParagraphStyle(name='SectionHeading',
# #                          fontName='Helvetica-Bold',
# #                          fontSize=14,
# #                          textColor=HEADER_COLOR,
# #                          spaceBefore=12,
# #                          spaceAfter=6))

# # styles.add(ParagraphStyle(name='SubHeading',
# #                          fontName='Helvetica-Bold',
# #                          fontSize=12,
# #                          textColor=colors.black,
# #                          spaceBefore=8,
# #                          spaceAfter=4))

# # styles.add(ParagraphStyle(name='NormalJustified',
# #                          fontName='Helvetica',
# #                          fontSize=10,
# #                          alignment=TA_JUSTIFY,
# #                          spaceAfter=12))

# # # --- 2. DEFINE CONTENT ---

# # # Top Header (Placeholder for Institution Name)
# # # institution_header = Paragraph("## DEPARTMENT OF COMPUTER APPLICATIONS ##", styles['h2'])
# # # review_date = Paragraph("Date of Review: 05-12-2025 (Friday)", styles['SectionHeading'])
# # # review_date.style.alignment = TA_RIGHT
# # # review_date.style.textColor = colors.black

# # # Project Contents List (as a Paragraph for simple layout)
# # # contents_list = Paragraph(
# # #     "<b>Project Contents:</b><br/>1. Project Title<br/>2. Project Abstract",
# # #     styles['Normal']
# # # )

# # # Main Title
# # project_title_text = "AI CODE DEBUGGER & REVIEWER"

# # # Detailed Abstract Content
# # abstract_problem = """
# # In the field of software development, novice developers and students frequently encounter significant hurdles when trying to interpret complex compiler error messages or identify logical bugs within their programs. This lack of immediate understanding often leads to stalled progress and inefficient learning cycles.
# # """
# # abstract_solution = """
# # The AI Code Debugger & Reviewer is designed as an intelligent technical assistant to bridge this gap. The system functions by accepting a snippet of buggy code provided by the user as input. Utilizing advanced Large Language Model (LLM) capabilities, the system analyzes the syntax and logic of the submission.
# # """
# # abstract_features = """
# # Upon analysis, the system generates a comprehensive three-part output: 1. Error Explanation: A clear description of the specific bug or logical error found. 2. Code Correction: A fully corrected and functional version of the code block. 3. Best Practices: Strategic tips and recommendations to help the developer avoid similar issues in the future and improve their coding style.
# # """
# # abstract_guardrails = """
# # To ensure the tool remains strictly educational and professional, rigorous safety guardrails are implemented. The model is restricted to analyzing code only and will strictly refuse to generate malware, malicious scripts, or non-technical content such as essays.
# # """

# # # --- 3. BUILD THE DOCUMENT STORY ---

# # doc = SimpleDocTemplate(PDF_FILENAME,
# #                         rightMargin=inch/2,
# #                         leftMargin=inch/2,
# #                         topMargin=inch/2,
# #                         bottomMargin=inch/2)

# # story = []

# # # Add Header and Separator
# # # story.append(institution_header)
# # story.append(Spacer(1, 0.25 * inch))
# # story.append(Paragraph("<hr/>", styles['Normal'])) # Horizontal Rule
# # story.append(Spacer(1, 0.25 * inch))

# # # Project Contents Section
# # # story.append(Paragraph("<b>PROJECT CONTENTS SUBMISSION</b>", styles['SectionHeading']))
# # # story.append(contents_list)
# # story.append(Spacer(1, 0.2 * inch))

# # # 1. Project Title
# # story.append(Paragraph("1. PROJECT TITLE", styles['SubHeading']))
# # story.append(Paragraph(project_title_text, styles['TitleStyle']))
# # story.append(Spacer(1, 0.2 * inch))

# # # 2. Abstract Section
# # story.append(Paragraph("2. ABSTRACT", styles['SubHeading']))

# # story.append(Paragraph("Problem Context:", styles['SubHeading']))
# # story.append(Paragraph(abstract_problem, styles['NormalJustified']))

# # story.append(Paragraph("Proposed Solution:", styles['SubHeading']))
# # story.append(Paragraph(abstract_solution, styles['NormalJustified']))

# # story.append(Paragraph("Key Features & Output:", styles['SubHeading']))
# # story.append(Paragraph(abstract_features, styles['NormalJustified']))

# # story.append(Paragraph("Safety & Compliance (Guardrails):", styles['SubHeading']))
# # story.append(Paragraph(abstract_guardrails, styles['NormalJustified']))

# # # Date Footer
# # story.append(Spacer(1, 0.5 * inch))
# # # story.append(review_date)

# # # --- 4. GENERATE PDF ---
# # try:
# #     doc.build(story)
# #     print(f"✅ Successfully created premium PDF: {PDF_FILENAME}")
# # except Exception as e:
# #     print(f"❌ Error generating PDF: {e}")



# from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, ListFlowable, ListItem
# from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
# from reportlab.lib.units import inch
# from reportlab.lib import colors
# from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY, TA_LEFT

# # --- 1. SETUP FILENAME & STYLES ---

# PDF_FILENAME = "Project_07_Review_0.pdf"

# # Define Colors for a "Premium" look
# PRIMARY_COLOR = colors.navy
# ACCENT_COLOR = colors.darkred
# TEXT_COLOR = colors.black

# styles = getSampleStyleSheet()

# # Custom Styles
# title_style = ParagraphStyle(
#     name='MainTitle',
#     parent=styles['Heading1'],
#     fontName='Helvetica-Bold',
#     fontSize=18,
#     textColor=ACCENT_COLOR,
#     alignment=TA_CENTER,
#     spaceAfter=20
# )

# heading_style = ParagraphStyle(
#     name='SectionHeading',
#     parent=styles['Heading2'],
#     fontName='Helvetica-Bold',
#     fontSize=14,
#     textColor=PRIMARY_COLOR,
#     spaceBefore=15,
#     spaceAfter=6
# )

# sub_heading_style = ParagraphStyle(
#     name='SubHeading',
#     parent=styles['Normal'],
#     fontName='Helvetica-Bold',
#     fontSize=11,
#     textColor=colors.black,
#     spaceBefore=10,
#     spaceAfter=2
# )

# body_style = ParagraphStyle(
#     name='BodyText',
#     parent=styles['Normal'],
#     fontName='Helvetica',
#     fontSize=11,
#     leading=14,
#     alignment=TA_JUSTIFY
# )

# bullet_style = ParagraphStyle(
#     name='BulletPoint',
#     parent=styles['Normal'],
#     fontName='Helvetica',
#     fontSize=11,
#     leading=14,
#     leftIndent=0
# )

# # --- 2. DEFINE EXACT CONTENT ---

# # Source: 
# dept_text = "Department of Computer Applications"
# # Source: 
# project_title_text = "PROJECT 07: AI CODE DEBUGGER & REVIEWER"

# # Exact Text provided by user
# abstract_problem = """
# In the field of software development, novice developers and students frequently encounter significant hurdles when trying to interpret complex compiler error messages or identify logical bugs within their programs. This lack of immediate understanding often leads to stalled progress and inefficient learning cycles.
# """

# abstract_solution = """
# The AI Code Debugger & Reviewer is designed as an intelligent technical assistant to bridge this gap. The system functions by accepting a snippet of buggy code provided by the user as input. Utilizing advanced Large Language Model (LLM) capabilities, the system analyzes the syntax and logic of the submission.
# """

# # Key Features Points
# feature_1 = "<b>Error Explanation:</b> A clear description of the specific bug or logical error found in the snippet."
# feature_2 = "<b>Code Correction:</b> A fully corrected and functional version of the code block."
# feature_3 = "<b>Best Practices:</b> Strategic tips and recommendations to help the developer avoid similar issues in the future and improve their coding style."

# abstract_safety = """
# To ensure the tool remains strictly educational and professional, rigorous safety guardrails are implemented. The model is restricted to analyzing code only and will strictly refuse to generate malware, malicious scripts, or non-technical content such as essays.
# """

# # Source: 
# date_text = "Date of Review: 05-12-2025 (Friday)"

# # --- 3. BUILD PDF ---

# doc = SimpleDocTemplate(PDF_FILENAME,
#                         pagesize=(8.5 * inch, 11 * inch),
#                         rightMargin=inch, leftMargin=inch,
#                         topMargin=inch, bottomMargin=inch)

# story = []

# # 1. Header (Department)
# story.append(Paragraph(f"<b>{dept_text.upper()}</b>", styles['Title']))
# story.append(Spacer(1, 0.1 * inch))
# story.append(Paragraph("___________________________________________________", styles['BodyText'])) # Divider line
# story.append(Spacer(1, 0.3 * inch))

# # 2. Project Contents List
# story.append(Paragraph("<b>Project Contents:</b>", styles['Normal']))
# story.append(Spacer(1, 0.1 * inch))
# # Using a bullet list for contents
# contents_list = ListFlowable([
#     ListItem(Paragraph("Project Title", styles['Normal'])),
#     ListItem(Paragraph("Project Abstract", styles['Normal']))
# ], bulletType='1', start=1, leftIndent=20)
# story.append(contents_list)
# story.append(Spacer(1, 0.3 * inch))

# # 3. Title Section
# story.append(Paragraph("1. PROJECT TITLE", heading_style))
# story.append(Paragraph(project_title_text, title_style))

# # 4. Abstract Section
# story.append(Paragraph("2. ABSTRACT", heading_style))

# # Problem Context
# story.append(Paragraph("Problem Context:", sub_heading_style))
# story.append(Paragraph(abstract_problem, body_style))

# # Proposed Solution
# story.append(Paragraph("Proposed Solution:", sub_heading_style))
# story.append(Paragraph(abstract_solution, body_style))

# # Key Features & Output
# story.append(Paragraph("Key Features & Output:", sub_heading_style))
# story.append(Paragraph("Upon analysis, the system generates a comprehensive three-part output:", body_style))
# story.append(Spacer(1, 0.1 * inch))

# # Features List
# features_list = ListFlowable([
#     ListItem(Paragraph(feature_1, bullet_style)),
#     ListItem(Paragraph(feature_2, bullet_style)),
#     ListItem(Paragraph(feature_3, bullet_style))
# ], bulletType='bullet', start='circle', leftIndent=20, spaceBefore=2, spaceAfter=2)
# story.append(features_list)

# # Safety
# story.append(Paragraph("Safety & Compliance (Guardrails):", sub_heading_style))
# story.append(Paragraph(abstract_safety, body_style))

# # 5. Footer Date
# story.append(Spacer(1, 0.6 * inch))
# story.append(Paragraph(f"<b>{date_text}</b>", ParagraphStyle('DateStyle', parent=styles['Normal'], alignment=TA_CENTER)))

# # Generate
# try:
#     doc.build(story)
#     print(f"✅ PDF Generated Successfully: {PDF_FILENAME}")
# except Exception as e:
#     print(f"❌ Error: {e}")






from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, ListFlowable, ListItem, Table, TableStyle
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY, TA_LEFT, TA_RIGHT

# --- 1. CONFIGURATION & COLORS ---

PDF_FILENAME = "Project_07_Review_0_Premium.pdf"

# Premium Color Palette (Hex Codes)
# Midnight Blue for Main Headers
COL_HEADER = colors.HexColor("#2c3e50") 
# Crimson Red for important Titles/Accents
COL_ACCENT = colors.HexColor("#c0392b")
# Dark Gray for body text (easier on eyes than pure black)
COL_TEXT = colors.HexColor("#2f3640")
# Light Blue/Grey background for the Title Box
COL_BG_LIGHT = colors.HexColor("#ecf0f1")

# --- 2. DEFINE STYLES ---

styles = getSampleStyleSheet()

# A. Main Title Style (Inside the Box)
style_title_box = ParagraphStyle(
    name='TitleBox',
    parent=styles['Normal'],
    fontName='Helvetica-Bold',
    fontSize=16,
    textColor=COL_ACCENT,
    alignment=TA_CENTER,
    leading=20
)

# B. Section Headings (e.g., "1. PROJECT TITLE")
style_heading = ParagraphStyle(
    name='SectionHeading',
    parent=styles['Heading2'],
    fontName='Helvetica-Bold',
    fontSize=14,
    textColor=COL_HEADER,
    spaceBefore=20,
    spaceAfter=10,
    borderPadding=5
)

# C. Sub-Headings (e.g., "Problem Context:")
style_sub_heading = ParagraphStyle(
    name='SubHeading',
    parent=styles['Normal'],
    fontName='Helvetica-Bold',
    fontSize=11,
    textColor=colors.black,
    spaceBefore=12,
    spaceAfter=6
)

# D. Body Text (Justified and clean)
style_body = ParagraphStyle(
    name='BodyText',
    parent=styles['Normal'],
    fontName='Helvetica',
    fontSize=11,
    textColor=COL_TEXT,
    leading=16,          # More space between lines
    alignment=TA_JUSTIFY,
    spaceAfter=10
)

# E. Bullet Points
style_bullet = ParagraphStyle(
    name='BulletPoint',
    parent=styles['Normal'],
    fontName='Helvetica',
    fontSize=11,
    textColor=COL_TEXT,
    leading=16,
    leftIndent=0
)

# --- 3. DEFINE CONTENT ---

# dept_text = "Department of Computer Applications"
# review_date_text = "Date of Review: 05-12-2025 (Friday)"

# Exact Content from User
project_title_str = "AI CODE DEBUGGER & REVIEWER"

abstract_problem = """
In the field of software development, novice developers and students frequently encounter significant hurdles when trying to interpret complex compiler error messages or identify logical bugs within their programs. This lack of immediate understanding often leads to stalled progress and inefficient learning cycles.
"""

abstract_solution = """
The AI Code Debugger & Reviewer is designed as an intelligent technical assistant to bridge this gap. The system functions by accepting a snippet of buggy code provided by the user as input. Utilizing advanced Large Language Model (LLM) capabilities, the system analyzes the syntax and logic of the submission.
"""

abstract_features_intro = "Upon analysis, the system generates a comprehensive three-part output:"

feat_1 = "<b>Error Explanation:</b> A clear description of the specific bug or logical error found in the snippet."
feat_2 = "<b>Code Correction:</b> A fully corrected and functional version of the code block."
feat_3 = "<b>Best Practices:</b> Strategic tips and recommendations to help the developer avoid similar issues in the future and improve their coding style."

abstract_safety = """
To ensure the tool remains strictly educational and professional, rigorous safety guardrails are implemented. The model is restricted to analyzing code only and will strictly refuse to generate malware, malicious scripts, or non-technical content such as essays.
"""

# --- 4. BUILD THE DOCUMENT ---

doc = SimpleDocTemplate(PDF_FILENAME,
                        pagesize=(8.5 * inch, 11 * inch),
                        rightMargin=inch, leftMargin=inch,
                        topMargin=inch, bottomMargin=inch)

story = []

# --- Header Section ---
# story.append(Paragraph(dept_text.upper(), 
#              ParagraphStyle('Header', parent=styles['Normal'], alignment=TA_CENTER, fontSize=12, textColor=colors.gray)))
story.append(Spacer(1, 0.1*inch))
# A thick colored line separator
story.append(Table([[""]], colWidths=[6.5*inch], style=[
    ('LINEBELOW', (0,0), (-1,-1), 2, COL_HEADER)
]))
story.append(Spacer(1, 0.4*inch))

# --- Project Contents List ---
# story.append(Paragraph("<b>Project Contents Submission:</b>", style_body))
# contents_list = ListFlowable([
#     ListItem(Paragraph("Project Title", style_bullet)),
#     ListItem(Paragraph("Project Abstract", style_bullet))
# ], bulletType='1', start=1, leftIndent=25)
# story.append(contents_list)
# story.append(Spacer(1, 0.3*inch))

# --- 1. Project Title (In a Box) ---
story.append(Paragraph("1. PROJECT TITLE", style_heading))

# Creating a table to act as a background box
title_data = [[Paragraph(project_title_str, style_title_box)]]
title_table = Table(title_data, colWidths=[6*inch])
title_table.setStyle(TableStyle([
    ('BACKGROUND', (0,0), (-1,-1), COL_BG_LIGHT),  # Light grey background
    ('BOX', (0,0), (-1,-1), 1, COL_HEADER),        # Dark Blue border
    ('TOPPADDING', (0,0), (-1,-1), 12),
    ('BOTTOMPADDING', (0,0), (-1,-1), 12),
]))
story.append(title_table)
story.append(Spacer(1, 0.2*inch))

# --- 2. Abstract Section ---
story.append(Paragraph("2. ABSTRACT", style_heading))

# Problem Context
story.append(Paragraph("Problem Context:", style_sub_heading))
story.append(Paragraph(abstract_problem, style_body))

# Proposed Solution
story.append(Paragraph("Proposed Solution:", style_sub_heading))
story.append(Paragraph(abstract_solution, style_body))

# Key Features
story.append(Paragraph("Key Features & Output:", style_sub_heading))
story.append(Paragraph(abstract_features_intro, style_body))

# Features Bullet Points
features_list = ListFlowable([
    ListItem(Paragraph(feat_1, style_bullet)),
    ListItem(Paragraph(feat_2, style_bullet)),
    ListItem(Paragraph(feat_3, style_bullet))
], bulletType='bullet', start='circle', leftIndent=25, spaceBefore=5)
story.append(features_list)
story.append(Spacer(1, 0.1*inch))

# Safety
story.append(Paragraph("Safety & Compliance (Guardrails):", style_sub_heading))
story.append(Paragraph(abstract_safety, style_body))

# --- Footer ---
# story.append(Spacer(1, 0.6*inch))
# story.append(Paragraph("_____________________________", ParagraphStyle('Line', alignment=TA_RIGHT)))
# story.append(Paragraph(f"<b>{review_date_text}</b>", 
#              ParagraphStyle('Date', parent=styles['Normal'], alignment=TA_RIGHT, fontSize=11)))

# Generate
try:
    doc.build(story)
    print(f"✅ PDF Generated Successfully: {PDF_FILENAME}")
except Exception as e:
    print(f"❌ Error: {e}")