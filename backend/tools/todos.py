"""
Todos tool - Task management
"""

from datetime import datetime
import uuid
from database import get_db_connection

class TodosTool:
    def add(self, title, description="", priority="medium", due_date=None):
        """Add a new todo item"""
        try:
            todo_id = str(uuid.uuid4())
            created_at = datetime.now().isoformat()
            
            conn = get_db_connection()
            cursor = conn.cursor()
            cursor.execute("""
                INSERT INTO todos (id, title, description, priority, status, due_date, created_at)
                VALUES (?, ?, ?, ?, ?, ?, ?)
            """, (todo_id, title, description, priority, "pending", due_date, created_at))
            conn.commit()
            conn.close()
            
            return {
                "success": True,
                "todo_id": todo_id,
                "title": title,
                "priority": priority,
                "message": f"Added todo: {title}"
            }
        except Exception as e:
            return {"success": False, "error": str(e)}
    
    def list_todos(self, filter_type="all"):
        """List all todos with optional filtering"""
        try:
            conn = get_db_connection()
            cursor = conn.cursor()
            
            if filter_type == "completed":
                cursor.execute("SELECT * FROM todos WHERE status = 'completed' ORDER BY completed_at DESC")
            elif filter_type == "pending":
                cursor.execute("SELECT * FROM todos WHERE status = 'pending' ORDER BY due_date ASC")
            elif filter_type == "high_priority":
                cursor.execute("SELECT * FROM todos WHERE priority = 'high' AND status = 'pending' ORDER BY due_date ASC")
            else:  # all
                cursor.execute("SELECT * FROM todos ORDER BY priority DESC, due_date ASC")
            
            todos = cursor.fetchall()
            conn.close()
            
            todos_list = []
            for todo in todos:
                todos_list.append({
                    "id": todo[0],
                    "title": todo[1],
                    "description": todo[2],
                    "priority": todo[3],
                    "status": todo[4],
                    "due_date": todo[5],
                    "created_at": todo[6]
                })
            
            return {
                "success": True,
                "filter": filter_type,
                "todos": todos_list,
                "count": len(todos_list)
            }
        except Exception as e:
            return {"success": False, "error": str(e)}
    
    def complete(self, todo_id):
        """Mark a todo item as complete"""
        try:
            conn = get_db_connection()
            cursor = conn.cursor()
            completed_at = datetime.now().isoformat()
            
            cursor.execute("""
                UPDATE todos 
                SET status = 'completed', completed_at = ?
                WHERE id = ?
            """, (completed_at, todo_id))
            
            conn.commit()
            conn.close()
            
            return {
                "success": True,
                "todo_id": todo_id,
                "message": "Todo marked as completed"
            }
        except Exception as e:
            return {"success": False, "error": str(e)}
    
    def prioritize(self, todo_id, priority):
        """Change priority of a todo item"""
        try:
            if priority not in ["low", "medium", "high"]:
                return {"success": False, "error": "Invalid priority"}
            
            conn = get_db_connection()
            cursor = conn.cursor()
            cursor.execute("""
                UPDATE todos 
                SET priority = ?
                WHERE id = ?
            """, (priority, todo_id))
            
            conn.commit()
            conn.close()
            
            return {
                "success": True,
                "todo_id": todo_id,
                "priority": priority,
                "message": f"Priority updated to {priority}"
            }
        except Exception as e:
            return {"success": False, "error": str(e)}
