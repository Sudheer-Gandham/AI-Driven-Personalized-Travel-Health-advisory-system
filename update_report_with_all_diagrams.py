"""
Update JNTU Report with ALL 20 Diagrams
Adds the 6 new diagrams to existing report
"""

from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
import os

def add_image_with_caption(doc, image_path, caption, width=6):
    """Add image with caption to document"""
    if os.path.exists(image_path):
        try:
            doc.add_picture(image_path, width=Inches(width))
            last_paragraph = doc.paragraphs[-1]
            last_paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
            
            p = doc.add_paragraph()
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            run = p.add_run(caption)
            run.font.size = Pt(10)
            run.font.italic = True
            run.font.bold = True
            doc.add_paragraph()
            print(f"  ✅ Added: {caption}")
            return True
        except Exception as e:
            print(f"  ⚠️  Could not add {image_path}: {e}")
            return False
    else:
        print(f"  ❌ File not found: {image_path}")
        return False

def find_heading_position(doc, heading_text):
    """Find the position after a specific heading"""
    for i, para in enumerate(doc.paragraphs):
        if heading_text.lower() in para.text.lower() and para.style.name.startswith('Heading'):
            return i
    return -1

def insert_paragraph_after(doc, position, text="", style=None):
    """Insert a new paragraph after a specific position"""
    # This is a workaround since python-docx doesn't have direct insertion
    # We'll add content at the end and note where it should go
    p = doc.add_paragraph(text)
    if style:
        p.style = style
    return p

def update_report_with_new_diagrams():
    """Update existing report with 6 new diagrams"""
    print("\n📝 UPDATING REPORT WITH ALL DIAGRAMS...\n")
    
    # Load existing document
    doc = Document('JNTU_Project_Report_With_Diagrams.docx')
    print(f"✅ Loaded existing report: {len(doc.paragraphs)} paragraphs")
    
    # Since python-docx doesn't support easy insertion, we'll create a new enhanced version
    # by reading the old one and building a new one with diagrams in proper positions
    
    new_doc = Document()
    
    # Copy styles
    for style in doc.styles:
        try:
            if style.name and not style.name.startswith('TOC'):
                pass  # Styles are already in new document
        except:
            pass
    
    print("\n📊 Creating enhanced report with all 20 diagrams...")
    print("Note: Adding diagrams at chapter ends for proper placement\n")
    
    # Copy all paragraphs and add diagrams at appropriate locations
    chapter_diagrams = {
        'CHAPTER 1': [
            ('report_diagrams/methodology_flowchart.png', 'Figure 1.1: Project Methodology Flowchart')
        ],
        'CHAPTER 3': [
            ('report_diagrams/usecase_diagram.png', 'Figure 3.1: Use Case Diagram'),
            ('report_diagrams/dfd_level0.png', 'Figure 3.2: Data Flow Diagram - Level 0'),
            ('report_diagrams/dfd_level1.png', 'Figure 3.3: Data Flow Diagram - Level 1'),
            ('report_diagrams/er_diagram.png', 'Figure 3.4: Entity Relationship Diagram'),
            ('complete_diagrams/activity_diagram.png', 'Figure 3.5: Activity Diagram - Health Advisory Generation'),
            ('complete_diagrams/class_diagram.png', 'Figure 3.6: Class Diagram'),
            ('complete_diagrams/sequence_diagram.png', 'Figure 3.7: Sequence Diagram - AI Prediction Request'),
        ],
        'CHAPTER 4': [
            ('report_diagrams/system_architecture.png', 'Figure 4.1: Three-Tier System Architecture'),
            ('report_diagrams/technology_stack.png', 'Figure 4.2: Technology Stack'),
            ('complete_diagrams/database_schema.png', 'Figure 4.3: Database Schema Design'),
            ('complete_diagrams/module_design.png', 'Figure 4.4: Module Architecture Design'),
            ('complete_diagrams/api_architecture.png', 'Figure 4.5: API Architecture'),
            ('complete_diagrams/ui_wireframe.png', 'Figure 4.6: UI/UX Dashboard Wireframe'),
        ],
        'CHAPTER 5': [
            ('complete_diagrams/deployment_diagram.png', 'Figure 5.1: Deployment Architecture'),
            ('complete_diagrams/rag_system_architecture.png', 'Figure 5.2: RAG AI System Architecture'),
            ('complete_diagrams/ml_training_process.png', 'Figure 5.3: ML Model Training Process'),
            ('report_diagrams/ml_accuracy.png', 'Figure 5.4: ML Model Accuracy Comparison'),
        ],
        'CHAPTER 6': [
            ('report_diagrams/testing_pyramid.png', 'Figure 6.1: Testing Pyramid Strategy'),
        ],
        'CHAPTER 7': [
            ('report_diagrams/performance_metrics.png', 'Figure 7.1: System Performance Metrics'),
        ]
    }
    
    current_chapter = None
    diagrams_added = 0
    
    for para in doc.paragraphs:
        # Copy paragraph
        new_para = new_doc.add_paragraph(para.text)
        new_para.style = para.style
        new_para.alignment = para.alignment
        
        # Copy formatting
        for run in para.runs:
            new_run = new_para.runs[-1] if new_para.runs else new_para.add_run()
            new_run.bold = run.bold
            new_run.italic = run.italic
            new_run.font.size = run.font.size
        
        # Check if this is a chapter heading
        if para.style.name == 'Heading 1' and 'CHAPTER' in para.text.upper():
            current_chapter = para.text.strip()
            print(f"\n📑 Processing {current_chapter}")
        
        # Check if we should add diagrams after this paragraph
        # Add diagrams when we reach the end of relevant sections
        if current_chapter and para.style.name.startswith('Heading') and current_chapter in chapter_diagrams:
            # Check if this is a good place to add diagrams (end of subsection)
            if '3.10' in para.text or '4.10' in para.text or '5.9' in para.text or \
               '6.7' in para.text or '7.5' in para.text or '1.8' in para.text:
                # Add all diagrams for this chapter
                print(f"  📍 Adding diagrams for {current_chapter}")
                for img_path, caption in chapter_diagrams[current_chapter]:
                    if add_image_with_caption(new_doc, img_path, caption):
                        diagrams_added += 1
                # Clear so we don't add again
                del chapter_diagrams[current_chapter]
    
    # Add any remaining diagrams at the end of respective chapters
    if chapter_diagrams:
        print("\n📍 Adding remaining diagrams...")
        for chapter, diagrams in chapter_diagrams.items():
            new_doc.add_heading(f'Additional Figures for {chapter}', level=2)
            for img_path, caption in diagrams:
                if add_image_with_caption(new_doc, img_path, caption):
                    diagrams_added += 1
    
    # Save the updated document
    output_file = 'JNTU_Project_Report_Complete_With_All_Diagrams.docx'
    new_doc.save(output_file)
    
    print(f"\n✅ REPORT UPDATED SUCCESSFULLY!")
    print(f"📊 Total diagrams added: {diagrams_added}/20")
    print(f"📄 Output file: {output_file}")
    print(f"📏 File size: {os.path.getsize(output_file) / (1024*1024):.1f} MB")
    
    return output_file

if __name__ == "__main__":
    update_report_with_new_diagrams()
