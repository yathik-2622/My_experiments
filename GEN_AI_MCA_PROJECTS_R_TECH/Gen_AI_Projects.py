from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, KeepTogether
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_CENTER, TA_LEFT

# --- CONFIGURATION ---
FILENAME = "GenAI_Project_Titles_Final.pdf"
HEADER_TEXT = "APPROVED GENAI PROJECT TITLES & DEFINITIONS"
SUBHEADER_TEXT = "Academic Year 2025-2026 | Department of Computer Applications"

# --- DATA ---
projects = [
    {
        "id": "01", "title": "AI Document Summarizer & Insight Extractor",
        "problem": "Professionals and students struggle to digest large technical reports and research papers quickly.",
        "input": "User uploads a PDF document (e.g., Research Paper, Annual Report).",
        "output": "A structured summary, key bullet points, and extracted keywords.",
        "data": "User-uploaded PDF file (Dynamic at runtime).",
        "guardrail": "STRICT: The model must refuse to answer queries that are not related to the uploaded document's content."
    },
    {
        "id": "02", "title": "Smart Email Rewriter & Tone Adjuster",
        "problem": "Employees often struggle to draft professional, polite, or formally structured emails.",
        "input": "Rough text (e.g., 'I cant come tomorrow').",
        "output": "Polished, professional email versions (Options: Formal, Polite, Direct).",
        "data": "None (Pre-trained LLM knowledge).",
        "guardrail": "STRICT: Refuse to generate offensive, harmful, political, or non-business content."
    },
    {
        "id": "03", "title": "Resume vs. Job Description Matcher",
        "problem": "Job seekers are rejected because their resumes lack specific keywords from the Job Description (JD).",
        "input": "Text of Resume and Text of Job Description.",
        "output": "Missing keywords list, matching score (0-100%), and specific improvement suggestions.",
        "data": "User-provided text inputs.",
        "guardrail": "STRICT: Only analyze the provided text; do not hallucinate job offers or career advice outside the context."
    },
    {
        "id": "04", "title": "Institutional Enquiry Chatbot (FAQ Bot)",
        "problem": "Administrative staff are overwhelmed by repetitive queries regarding admissions, fees, and facilities.",
        "input": "User Query (e.g., 'When is the last date for fees?').",
        "output": "Accurate answer based strictly on the Institution's rulebook.",
        "data": "Defined context file (faq.txt) containing institution rules.",
        "guardrail": "STRICT: Answer ONLY questions found in the provided knowledge base. For unknown queries, reply 'Please contact Admin'."
    },
    {
        "id": "05", "title": "Smart Study Notes Generator",
        "problem": "Students spend excessive time manually summarizing textbook chapters into revision notes.",
        "input": "Topic Name or Text Chunk from a textbook.",
        "output": "Structured notes with Definitions, Key Concepts, and Examples.",
        "data": "User-provided text.",
        "guardrail": "STRICT: Output must be in educational format. Refuse casual chat or entertainment queries."
    },
    {
        "id": "06", "title": "AI Mock Interview Coach",
        "problem": "Students lack platforms to practice technical interview questions and get immediate feedback.",
        "input": "User selects a topic (e.g., 'Python').",
        "output": "AI asks a question -> User answers -> AI rates the answer (1-10) and suggests improvements.",
        "data": "None (Pre-trained LLM).",
        "guardrail": "STRICT: Act strictly as an interviewer. Do not answer questions for the user; only ask and evaluate."
    },
    {
        "id": "07", "title": "AI Code Debugger & Reviewer",
        "problem": "Novice developers struggle to understand compiler error messages or logical bugs.",
        "input": "Snippet of buggy code.",
        "output": "Explanation of the bug, corrected code block, and best practice tips.",
        "data": "User-provided code.",
        "guardrail": "STRICT: Analyze code only. Refuse to generate malware, malicious scripts, or write essays."
    },
    {
        "id": "08", "title": "Customer Sentiment Analysis Tool",
        "problem": "Brands cannot manually process thousands of comments to understand customer feedback.",
        "input": "A text comment or review.",
        "output": "Classification Label: Positive, Negative, or Neutral.",
        "data": "User-provided text.",
        "guardrail": "STRICT: Output must be a strictly formatted classification label only. No conversational text."
    },
    {
        "id": "09", "title": "Natural Language to SQL Generator",
        "problem": "Business managers need data insights but do not know how to write complex SQL queries.",
        "input": "Natural English question (e.g., 'Show me students with marks > 90').",
        "output": "Valid SQL Query (e.g., 'SELECT * FROM students WHERE marks > 90;').",
        "data": "Schema definition (provided in system prompt).",
        "guardrail": "STRICT: Generate SQL code only. Do not execute commands or explain extraneous concepts."
    },
    {
        "id": "10", "title": "RAG-Based Study Material Q&A",
        "problem": "Students struggle to find specific answers inside large, 500-page reference books.",
        "input": "User Query + Uploaded PDF Textbook.",
        "output": "Precise answer cited directly from the document.",
        "data": "Uploaded PDF.",
        "guardrail": "STRICT: 'I can only answer from the provided study material.' Reject general knowledge queries."
    },
    {
        "id": "11", "title": "Mental Wellness Companion (Non-Medical)",
        "problem": "Students often face stress and need a safe, judgment-free space to vent.",
        "input": "User conversation/chat.",
        "output": "Empathetic, supportive responses and stress-relief tips.",
        "data": "System Prompt with empathy guidelines.",
        "guardrail": "STRICT: Non-Medical only. Must redirect to professional doctors if self-harm or serious conditions are mentioned."
    },
    {
        "id": "12", "title": "Automated Quiz Generator",
        "problem": "Teachers spend hours manually creating Multiple Choice Questions (MCQs) for exams.",
        "input": "A paragraph of text or a topic.",
        "output": "5 MCQs with 4 options and the correct answer key.",
        "data": "User-provided text.",
        "guardrail": "STRICT: Generate only Quizzes. Do not summarize or chat."
    },
    {
        "id": "13", "title": "Product Review Insight Summarizer",
        "problem": "E-commerce buyers cannot read hundreds of reviews to decide on a product.",
        "input": "List of customer reviews.",
        "output": "Consolidated 'Pros' and 'Cons' list.",
        "data": "User-provided text reviews.",
        "guardrail": "STRICT: Summarize strictly based on the reviews provided. Do not invent features."
    },
    {
        "id": "14", "title": "Smart Recipe & Meal Planner",
        "problem": "Individuals often have ingredients but lack knowledge of what meals they can prepare.",
        "input": "List of available ingredients (e.g., 'Chicken, Onion, Tomato').",
        "output": "Suggested Recipe Name and Cooking Instructions.",
        "data": "None (Pre-trained LLM).",
        "guardrail": "STRICT: Provide recipes only. Refuse non-food related queries."
    },
    {
        "id": "15", "title": "Legal Policy Simplifier",
        "problem": "Employees and common people struggle to understand complex legal language in contracts.",
        "input": "Legal text paragraph.",
        "output": "Simplified, plain English explanation.",
        "data": "User-provided legal text.",
        "guardrail": "STRICT: Must include disclaimer: 'This is not legal advice.' Simplify text only."
    }
]

def create_pdf():
    doc = SimpleDocTemplate(FILENAME, pagesize=A4, rightMargin=40, leftMargin=40, topMargin=40, bottomMargin=40)
    story = []

    # Styles
    styles = getSampleStyleSheet()
    
    # Custom Styles
    style_title = ParagraphStyle('MainTitle', parent=styles['Heading1'], fontSize=22, textColor=colors.navy, alignment=TA_CENTER, spaceAfter=10)
    style_subtitle = ParagraphStyle('SubTitle', parent=styles['Heading2'], fontSize=12, textColor=colors.grey, alignment=TA_CENTER, spaceAfter=30)
    style_proj_header = ParagraphStyle('ProjHeader', parent=styles['Heading3'], fontSize=14, textColor=colors.white, backColor=colors.darkblue, borderPadding=8, spaceBefore=15, spaceAfter=10)
    style_label = ParagraphStyle('Label', parent=styles['BodyText'], fontSize=10, textColor=colors.darkslategrey, fontName='Helvetica-Bold')
    style_body = ParagraphStyle('Body', parent=styles['BodyText'], fontSize=10, textColor=colors.black, leading=14, spaceAfter=6)
    style_guardrail = ParagraphStyle('Guardrail', parent=styles['BodyText'], fontSize=9, textColor=colors.darkred, backColor=colors.mistyrose, borderPadding=5, spaceBefore=5)

    # Header
    story.append(Paragraph(HEADER_TEXT, style_title))
    story.append(Paragraph(SUBHEADER_TEXT, style_subtitle))
    story.append(Spacer(1, 10))

    # Loop through projects
    for p in projects:
        # Keep project block together to avoid awkward page breaks
        elements = []
        
        # Project Title Bar
        title_text = f"PROJECT {p['id']}: {p['title'].upper()}"
        elements.append(Paragraph(title_text, style_proj_header))

        # Content Table for alignment
        # We use paragraphs inside the table for wrapping
        
        elements.append(Paragraph("Problem Statement:", style_label))
        elements.append(Paragraph(p['problem'], style_body))
        
        elements.append(Paragraph("Input:", style_label))
        elements.append(Paragraph(p['input'], style_body))
        
        elements.append(Paragraph("Output:", style_label))
        elements.append(Paragraph(p['output'], style_body))
        
        elements.append(Paragraph("Data Requirements:", style_label))
        elements.append(Paragraph(p['data'], style_body))

        # Guardrail Box
        elements.append(Paragraph(f"<b>GUARDRAILS (Safety Protocol):</b><br/>{p['guardrail']}", style_guardrail))
        
        elements.append(Spacer(1, 15))
        
        story.append(KeepTogether(elements))

    # Build
    doc.build(story)
    print(f"PDF Generated Successfully: {FILENAME}")

if __name__ == "__main__":
    create_pdf()