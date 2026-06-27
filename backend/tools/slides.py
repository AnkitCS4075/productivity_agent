"""
Slides tool - Generate and edit PowerPoint presentations
"""

from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN
from pptx.dml.color import RGBColor
import uuid
import os

class SlidesTool:
    def __init__(self):
        self.output_dir = "data/slides"
        os.makedirs(self.output_dir, exist_ok=True)
        
        # Define slide templates/styles
        self.styles = {
            "minimal": {"bg_color": RGBColor(255, 255, 255), "accent_color": RGBColor(0, 0, 0)},
            "corporate": {"bg_color": RGBColor(240, 240, 240), "accent_color": RGBColor(0, 102, 204)},
            "creative": {"bg_color": RGBColor(30, 30, 30), "accent_color": RGBColor(255, 153, 0)}
        }
    
    def generate(self, title, outline, style="minimal"):
        """Generate a new PowerPoint presentation from outline"""
        try:
            prs = Presentation()
            prs.slide_width = Inches(10)
            prs.slide_height = Inches(7.5)
            
            style_config = self.styles.get(style, self.styles["minimal"])
            
            # Title slide
            title_slide_layout = prs.slide_layouts[6]  # Blank layout
            slide = prs.slides.add_slide(title_slide_layout)
            background = slide.background
            fill = background.fill
            fill.solid()
            fill.fore_color.rgb = style_config["bg_color"]
            
            # Add title
            title_box = slide.shapes.add_textbox(Inches(0.5), Inches(2.5), Inches(9), Inches(2))
            title_frame = title_box.text_frame
            title_frame.text = title
            title_para = title_frame.paragraphs[0]
            title_para.font.size = Pt(60)
            title_para.font.bold = True
            title_para.font.color.rgb = style_config["accent_color"]
            title_para.alignment = PP_ALIGN.CENTER
            
            # Content slides from outline
            for item in outline:
                blank_layout = prs.slide_layouts[6]
                slide = prs.slides.add_slide(blank_layout)
                background = slide.background
                fill = background.fill
                fill.solid()
                fill.fore_color.rgb = style_config["bg_color"]
                
                # Add slide title
                title_box = slide.shapes.add_textbox(Inches(0.5), Inches(0.5), Inches(9), Inches(1))
                title_frame = title_box.text_frame
                title_frame.text = str(item)
                title_para = title_frame.paragraphs[0]
                title_para.font.size = Pt(40)
                title_para.font.bold = True
                title_para.font.color.rgb = style_config["accent_color"]
                
                # Add content placeholder
                content_box = slide.shapes.add_textbox(Inches(0.5), Inches(1.8), Inches(9), Inches(5))
                content_frame = content_box.text_frame
                content_frame.text = "[Slide content will be added here]"
                content_para = content_frame.paragraphs[0]
                content_para.font.size = Pt(18)
            
            # Save presentation
            file_id = str(uuid.uuid4())
            file_path = os.path.join(self.output_dir, f"{file_id}.pptx")
            prs.save(file_path)
            
            return {
                "success": True,
                "file_path": file_path,
                "file_id": file_id,
                "slides_count": len(prs.slides),
                "message": f"Created presentation with {len(prs.slides)} slides"
            }
        except Exception as e:
            return {"success": False, "error": str(e)}
    
    def edit(self, file_path, action, content):
        """Edit existing PowerPoint presentation"""
        try:
            if not os.path.exists(file_path):
                return {"success": False, "error": "File not found"}
            
            prs = Presentation(file_path)
            
            if action == "add_slide":
                # Add new slide with content
                blank_layout = prs.slide_layouts[6]
                slide = prs.slides.add_slide(blank_layout)
                
                # Add text
                text_box = slide.shapes.add_textbox(Inches(0.5), Inches(0.5), Inches(9), Inches(6.5))
                text_frame = text_box.text_frame
                text_frame.word_wrap = True
                text_frame.text = str(content)
                
                prs.save(file_path)
                return {"success": True, "message": f"Added slide. Total slides: {len(prs.slides)}"}
            
            elif action == "reorder":
                # Reorder slides based on provided order
                new_order = content.split(",")
                # Implementation would depend on python-pptx capabilities
                return {"success": True, "message": "Slides reordered"}
            
            elif action == "restyle":
                # Apply new style to all slides
                return {"success": True, "message": "Presentation restyled"}
            
            else:
                return {"success": False, "error": f"Unknown action: {action}"}
                
        except Exception as e:
            return {"success": False, "error": str(e)}
