from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, ListFlowable, ListItem, Table, TableStyle, PageBreak
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY, TA_LEFT, TA_RIGHT

# --- 1. CONFIGURATION ---

PDF_FILENAME = "Project_07_Review_1_Premium.pdf"

# Premium Colors
COL_HEADER = colors.HexColor("#2c3e50")   # Midnight Blue
COL_ACCENT = colors.HexColor("#c0392b")   # Crimson
COL_TEXT = colors.HexColor("#2f3640")     # Dark Gray
COL_BG_LIGHT = colors.HexColor("#ecf0f1") # Light Gray

styles = getSampleStyleSheet()

# --- 2. STYLES ---

style_title = ParagraphStyle('Title', parent=styles['Normal'], fontName='Helvetica-Bold', fontSize=18, textColor=COL_ACCENT, alignment=TA_CENTER, spaceAfter=20)
style_heading = ParagraphStyle('Heading', parent=styles['Heading2'], fontName='Helvetica-Bold', fontSize=14, textColor=COL_HEADER, spaceBefore=15, spaceAfter=8)
style_subheading = ParagraphStyle('SubHeading', parent=styles['Normal'], fontName='Helvetica-Bold', fontSize=11, textColor=colors.black, spaceBefore=10, spaceAfter=4)
style_body = ParagraphStyle('Body', parent=styles['Normal'], fontName='Helvetica', fontSize=11, textColor=COL_TEXT, leading=15, alignment=TA_JUSTIFY, spaceAfter=8)
style_bullet = ParagraphStyle('Bullet', parent=styles['Normal'], fontName='Helvetica', fontSize=11, textColor=COL_TEXT, leading=15)

# --- 3. CONTENT DATA ---

dept_text = "AI CODE DEBUGGER & REVIEWER"
review_title = "1st Review – SYSTEM ANALYSIS & SPECIFICATION"
date_text = "Date of Review: 10-01-2026 (Saturday)"

# Content Lists
feasibility_items = [
    "<b>Technical Feasibility:</b> The project utilizes established Large Language Models (LLMs) effective for code analysis. Python libraries allow easy integration.",
    "<b>Operational Feasibility:</b> Designed for novice developers with a simple input-output workflow requiring no complex training.",
    "<b>Economic Feasibility:</b> Viable for academic submission using open-source models or cost-effective APIs."
]

existing_drawbacks = [
    "<b>Time-Consuming:</b> Searching for specific error codes online takes significant time.",
    "<b>Lack of Explanations:</b> Compilers identify error locations but often fail to explain the 'why'.",
    "<b>Generic Feedback:</b> Online solutions may not apply to the specific user code."
]

proposed_benefits = [
    "<b>Instant Feedback:</b> Drastically reduces debugging time.",
    "<b>Educational Growth:</b> Explains bugs and suggests best practices.",
    "<b>Safety:</b> Strict guardrails prevent the generation of malicious scripts."
]

hardware_config = [
    "<b>Processor:</b> Intel Core i5 / AMD Ryzen 5",
    "<b>RAM:</b> 16 GB (Recommended)",
    "<b>Storage:</b> 512 GB SSD",
    "<b>GPU:</b> NVIDIA GeForce RTX 3050 (Optional for local models)"
]

software_config = [
    "<b>Operating System:</b> Windows 10/11 or Linux",
    "<b>Language:</b> Python 3.10+",
    "<b>Frameworks:</b> LangChain, Streamlit",
    "<b>IDE:</b> Visual Studio Code"
]

# --- 4. BUILD PDF ---

doc = SimpleDocTemplate(PDF_FILENAME, pagesize=(8.5*inch, 11*inch), rightMargin=inch, leftMargin=inch, topMargin=inch, bottomMargin=inch)
story = []

# Header
story.append(Paragraph(dept_text.upper(), ParagraphStyle('Head', parent=styles['Normal'], alignment=TA_CENTER, fontSize=12, textColor=colors.gray)))
story.append(Spacer(1, 0.1*inch))
story.append(Table([[""]], colWidths=[6.5*inch], style=[('LINEBELOW', (0,0), (-1,-1), 2, COL_HEADER)]))
story.append(Spacer(1, 0.3*inch))

# Main Title
story.append(Paragraph(review_title, style_title))
story.append(Spacer(1, 0.2*inch))

# --- SYSTEM ANALYSIS ---
story.append(Paragraph("1. SYSTEM ANALYSIS", style_heading))

story.append(Paragraph("Feasibility Study", style_subheading))
story.append(ListFlowable([ListItem(Paragraph(t, style_bullet)) for t in feasibility_items], bulletType='bullet', start='circle', leftIndent=20))

story.append(Paragraph("Existing System", style_subheading))
story.append(Paragraph("Currently, developers rely on manual debugging, StackOverflow searches, or basic IDE linters.", style_body))

story.append(Paragraph("Drawbacks of Existing System", style_subheading))
story.append(ListFlowable([ListItem(Paragraph(t, style_bullet)) for t in existing_drawbacks], bulletType='bullet', start='circle', leftIndent=20))

story.append(Paragraph("Proposed System", style_subheading))
story.append(Paragraph("The <b>AI Code Debugger & Reviewer</b> accepts buggy code, detects errors, and provides detailed explanations, corrected code, and best practice tips.", style_body))

story.append(Paragraph("Benefits of Proposed System", style_subheading))
story.append(ListFlowable([ListItem(Paragraph(t, style_bullet)) for t in proposed_benefits], bulletType='bullet', start='circle', leftIndent=20))

story.append(Paragraph("Scope of the Project", style_subheading))
story.append(Paragraph("The scope is limited to analyzing user-provided code snippets. It strictly functions as a debugger and refuses to generate non-technical content or malware.", style_body))

story.append(PageBreak()) # Move Specs to next page for cleanliness

# --- SYSTEM SPECIFICATION ---
story.append(Paragraph("2. SYSTEM SPECIFICATION", style_heading))

story.append(Paragraph("Hardware Configuration", style_subheading))
story.append(ListFlowable([ListItem(Paragraph(t, style_bullet)) for t in hardware_config], bulletType='bullet', start='square', leftIndent=20))

story.append(Paragraph("Software Configuration", style_subheading))
story.append(ListFlowable([ListItem(Paragraph(t, style_bullet)) for t in software_config], bulletType='bullet', start='square', leftIndent=20))

# Footer
story.append(Spacer(1, 0.8*inch))
story.append(Paragraph("_____________________________", ParagraphStyle('Line', alignment=TA_RIGHT)))
story.append(Paragraph(f"<b>{date_text}</b>", ParagraphStyle('Date', parent=styles['Normal'], alignment=TA_RIGHT, fontSize=11)))

# Generate
try:
    doc.build(story)
    print(f"✅ PDF Generated Successfully: {PDF_FILENAME}")
except Exception as e:
    print(f"❌ Error: {e}")