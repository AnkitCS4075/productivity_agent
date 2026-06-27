"""
Calendar tool - Manage calendar events
"""

from datetime import datetime, timedelta
import json
import uuid
from database import get_db_connection
import os

class CalendarTool:
    def __init__(self):
        self.calendar_file = "data/calendar_events.json"
        os.makedirs("data", exist_ok=True)
        self._load_calendar()
    
    def _load_calendar(self):
        """Load calendar events from file"""
        if not os.path.exists(self.calendar_file):
            self.events = {}
        else:
            with open(self.calendar_file, 'r') as f:
                self.events = json.load(f)
    
    def _save_calendar(self):
        """Save calendar events to file"""
        with open(self.calendar_file, 'w') as f:
            json.dump(self.events, f, indent=2)
    
    def read_events(self, date, duration_days=1):
        """Read calendar events for a date range"""
        try:
            if date.lower() == "today":
                start_date = datetime.now().date()
            else:
                start_date = datetime.strptime(date, "%Y-%m-%d").date()
            
            end_date = start_date + timedelta(days=duration_days)
            
            events_in_range = []
            for event_id, event in self.events.items():
                event_date = datetime.fromisoformat(event["start_time"]).date()
                if start_date <= event_date <= end_date:
                    events_in_range.append(event)
            
            return {
                "success": True,
                "date_range": f"{start_date} to {end_date}",
                "events": sorted(events_in_range, key=lambda x: x["start_time"]),
                "count": len(events_in_range)
            }
        except Exception as e:
            return {"success": False, "error": str(e)}
    
    def create_event(self, title, start_time, end_time, description="", attendees=None):
        """Create a new calendar event"""
        try:
            if attendees is None:
                attendees = []
            
            event_id = str(uuid.uuid4())
            event = {
                "id": event_id,
                "title": title,
                "start_time": start_time,
                "end_time": end_time,
                "description": description,
                "attendees": attendees,
                "created_at": datetime.now().isoformat()
            }
            
            self.events[event_id] = event
            self._save_calendar()
            
            # Also save to database
            conn = get_db_connection()
            cursor = conn.cursor()
            cursor.execute("""
                INSERT INTO calendar_events (id, title, start_time, end_time, description, attendees, created_at)
                VALUES (?, ?, ?, ?, ?, ?, ?)
            """, (event_id, title, start_time, end_time, description, json.dumps(attendees), event["created_at"]))
            conn.commit()
            conn.close()
            
            return {
                "success": True,
                "event_id": event_id,
                "message": f"Event '{title}' created successfully"
            }
        except Exception as e:
            return {"success": False, "error": str(e)}
    
    def find_free_slots(self, duration_minutes, date, attendees=None):
        """Find free time slots for a meeting"""
        try:
            if attendees is None:
                attendees = []
            
            if date.lower() == "today":
                target_date = datetime.now().date()
            else:
                target_date = datetime.strptime(date, "%Y-%m-%d").date()
            
            # Get events for the day
            day_events = []
            for event in self.events.values():
                event_date = datetime.fromisoformat(event["start_time"]).date()
                if event_date == target_date:
                    day_events.append({
                        "start": datetime.fromisoformat(event["start_time"]),
                        "end": datetime.fromisoformat(event["end_time"])
                    })
            
            # Sort events
            day_events.sort(key=lambda x: x["start"])
            
            # Find free slots (business hours 9 AM to 6 PM)
            free_slots = []
            work_start = datetime.combine(target_date, datetime.min.time()).replace(hour=9)
            work_end = datetime.combine(target_date, datetime.min.time()).replace(hour=18)
            
            current_time = work_start
            for event in day_events:
                if current_time + timedelta(minutes=duration_minutes) <= event["start"]:
                    free_slots.append({
                        "start": current_time.isoformat(),
                        "end": (current_time + timedelta(minutes=duration_minutes)).isoformat()
                    })
                current_time = max(current_time, event["end"])
            
            # Check if there's space at the end of the day
            if current_time + timedelta(minutes=duration_minutes) <= work_end:
                free_slots.append({
                    "start": current_time.isoformat(),
                    "end": (current_time + timedelta(minutes=duration_minutes)).isoformat()
                })
            
            return {
                "success": True,
                "date": date,
                "duration_minutes": duration_minutes,
                "free_slots": free_slots[:5],  # Return top 5 slots
                "count": len(free_slots)
            }
        except Exception as e:
            return {"success": False, "error": str(e)}
