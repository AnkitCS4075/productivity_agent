"""
Meetings tool - Schedule meetings and process notes
"""

from datetime import datetime
import json
import uuid
from database import get_db_connection
import os

class MeetingsTool:
    def __init__(self):
        self.meetings_dir = "data/meetings"
        os.makedirs(self.meetings_dir, exist_ok=True)
    
    def schedule_meeting(self, title, start_time, duration_minutes, attendees, description=""):
        """Schedule a meeting with attendees"""
        try:
            meeting_id = str(uuid.uuid4())
            meeting = {
                "id": meeting_id,
                "title": title,
                "start_time": start_time,
                "duration_minutes": duration_minutes,
                "attendees": attendees,
                "description": description,
                "created_at": datetime.now().isoformat()
            }
            
            # Save to database
            conn = get_db_connection()
            cursor = conn.cursor()
            cursor.execute("""
                INSERT INTO meetings (id, title, start_time, duration_minutes, attendees, description, created_at)
                VALUES (?, ?, ?, ?, ?, ?, ?)
            """, (meeting_id, title, start_time, duration_minutes, json.dumps(attendees), description, meeting["created_at"]))
            conn.commit()
            conn.close()
            
            # Save meeting details to file
            meeting_file = os.path.join(self.meetings_dir, f"{meeting_id}.json")
            with open(meeting_file, 'w') as f:
                json.dump(meeting, f, indent=2)
            
            return {
                "success": True,
                "meeting_id": meeting_id,
                "title": title,
                "attendees": attendees,
                "message": f"Meeting '{title}' scheduled successfully. Invites would be sent to: {', '.join(attendees)}"
            }
        except Exception as e:
            return {"success": False, "error": str(e)}
    
    def ingest_notes(self, meeting_id, notes):
        """Process meeting notes and generate summary + action items"""
        try:
            # Parse notes to extract action items and create summary
            summary = self._generate_summary(notes)
            action_items = self._extract_action_items(notes)
            
            # Update meeting record
            conn = get_db_connection()
            cursor = conn.cursor()
            cursor.execute("""
                UPDATE meetings 
                SET notes = ?, summary = ?, action_items = ?
                WHERE id = ?
            """, (notes, json.dumps(summary), json.dumps(action_items), meeting_id))
            conn.commit()
            conn.close()
            
            # Also save to file
            meeting_file = os.path.join(self.meetings_dir, f"{meeting_id}_notes.json")
            with open(meeting_file, 'w') as f:
                json.dump({
                    "notes": notes,
                    "summary": summary,
                    "action_items": action_items,
                    "processed_at": datetime.now().isoformat()
                }, f, indent=2)
            
            return {
                "success": True,
                "meeting_id": meeting_id,
                "summary": summary,
                "action_items": action_items
            }
        except Exception as e:
            return {"success": False, "error": str(e)}
    
    def _generate_summary(self, notes):
        """Generate summary from meeting notes (simplified version)"""
        lines = notes.split('\n')
        summary_lines = []
        for line in lines:
            if line.strip() and len(line.strip()) > 10:
                summary_lines.append(line.strip())
        
        return " ".join(summary_lines[:3]) if summary_lines else notes
    
    def _extract_action_items(self, notes):
        """Extract action items from notes"""
        action_items = []
        lines = notes.split('\n')
        
        for line in lines:
            line_lower = line.lower()
            if any(keyword in line_lower for keyword in ['action:', 'todo:', 'task:', 'follow up', 'needs to']):
                action_items.append(line.strip())
        
        return action_items if action_items else ["Review meeting notes and follow up as needed"]
