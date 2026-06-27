"""
Main Flask application for Productivity Agent
Implements the LLM-driven tool-calling agent with confirmation flow
"""

import os
import json
import requests
from flask import Flask, request, jsonify
from flask_cors import CORS
from dotenv import load_dotenv
from anthropic import Anthropic
from tools.slides import SlidesTool
from tools.calendar import CalendarTool
from tools.meetings import MeetingsTool
from tools.todos import TodosTool
from tools.data_analysis import DataAnalysisTool
from database import init_db

load_dotenv()

app = Flask(__name__)
CORS(app)

# Initialize database
init_db()

# Initialize tools
slides_tool = SlidesTool()
calendar_tool = CalendarTool()
meetings_tool = MeetingsTool()
todos_tool = TodosTool()
analysis_tool = DataAnalysisTool()

# LLM configuration
LLM_PROVIDER = os.getenv("LLM_PROVIDER", "").strip().lower()
if not LLM_PROVIDER:
    LLM_PROVIDER = "anthropic" if os.getenv("ANTHROPIC_API_KEY") else "lmstudio"

LMSTUDIO_API_URL = os.getenv("LMSTUDIO_API_URL", "http://127.0.0.1:11434/v1/chat/completions")
LMSTUDIO_MODEL = os.getenv("LMSTUDIO_MODEL", "llama-2-7b-chat")

client = None
if LLM_PROVIDER == "anthropic":
    api_key = os.getenv("ANTHROPIC_API_KEY")
    if not api_key:
        print("ANTHROPIC_API_KEY not set; falling back to LM Studio")
        LLM_PROVIDER = "lmstudio"
    else:
        client = Anthropic(api_key=api_key)

# Session store for conversations
sessions = {}


def call_llm(messages, system_prompt, tools=None):
    """Call the configured LLM provider."""
    if LLM_PROVIDER == "anthropic":
        return client.messages.create(
            model="claude-3-5-sonnet-20241022",
            max_tokens=4096,
            system=system_prompt,
            tools=tools,
            messages=messages
        )

    if LLM_PROVIDER == "lmstudio":
        payload = {
            "model": LMSTUDIO_MODEL,
            "messages": [{"role": "system", "content": system_prompt}] + messages,
            "max_tokens": 4096
        }
        try:
            response = requests.post(LMSTUDIO_API_URL, json=payload, timeout=120)
            response.raise_for_status()
        except requests.exceptions.RequestException as exc:
            raise RuntimeError(f"LM Studio request failed for {LMSTUDIO_API_URL}: {exc}") from exc
        return response.json()

    raise RuntimeError(f"Unsupported LLM_PROVIDER: {LLM_PROVIDER}")

def get_tool_definitions():
    """Define all available tools for Claude"""
    return [
        {
            "name": "slides_generate",
            "description": "Generate a new PowerPoint presentation from a title and outline",
            "input_schema": {
                "type": "object",
                "properties": {
                    "title": {"type": "string", "description": "Title of the presentation"},
                    "outline": {"type": "array", "items": {"type": "string"}, "description": "Slide outlines/topics"},
                    "style": {"type": "string", "enum": ["minimal", "corporate", "creative"], "description": "Presentation style"}
                },
                "required": ["title", "outline", "style"]
            }
        },
        {
            "name": "slides_edit",
            "description": "Edit an existing PowerPoint presentation - add slides, reorder, or restyle",
            "input_schema": {
                "type": "object",
                "properties": {
                    "file_path": {"type": "string", "description": "Path to existing PPTX file"},
                    "action": {"type": "string", "enum": ["add_slide", "reorder", "restyle"], "description": "Type of edit"},
                    "content": {"type": "string", "description": "Content for the action"}
                },
                "required": ["file_path", "action", "content"]
            }
        },
        {
            "name": "calendar_read",
            "description": "Read calendar events for a specific day or date range",
            "input_schema": {
                "type": "object",
                "properties": {
                    "date": {"type": "string", "description": "Date (YYYY-MM-DD) or 'today'"},
                    "duration_days": {"type": "integer", "description": "Number of days to show (default 1)"}
                },
                "required": ["date"]
            }
        },
        {
            "name": "calendar_create_event",
            "description": "Create a new calendar event",
            "input_schema": {
                "type": "object",
                "properties": {
                    "title": {"type": "string", "description": "Event title"},
                    "start_time": {"type": "string", "description": "Start time (ISO 8601)"},
                    "end_time": {"type": "string", "description": "End time (ISO 8601)"},
                    "description": {"type": "string", "description": "Event description"},
                    "attendees": {"type": "array", "items": {"type": "string"}, "description": "Attendee emails"}
                },
                "required": ["title", "start_time", "end_time"]
            }
        },
        {
            "name": "calendar_find_slots",
            "description": "Find free time slots for a meeting",
            "input_schema": {
                "type": "object",
                "properties": {
                    "duration_minutes": {"type": "integer", "description": "Required duration in minutes"},
                    "date": {"type": "string", "description": "Date to search (YYYY-MM-DD)"},
                    "attendees": {"type": "array", "items": {"type": "string"}, "description": "Attendee emails"}
                },
                "required": ["duration_minutes", "date"]
            }
        },
        {
            "name": "meetings_schedule",
            "description": "Schedule a meeting with attendees and send invites",
            "input_schema": {
                "type": "object",
                "properties": {
                    "title": {"type": "string", "description": "Meeting title"},
                    "start_time": {"type": "string", "description": "Start time (ISO 8601)"},
                    "duration_minutes": {"type": "integer", "description": "Duration in minutes"},
                    "attendees": {"type": "array", "items": {"type": "string"}, "description": "Attendee emails"},
                    "description": {"type": "string", "description": "Meeting description"}
                },
                "required": ["title", "start_time", "duration_minutes", "attendees"]
            }
        },
        {
            "name": "meetings_ingest_notes",
            "description": "Process meeting notes or transcript and generate summary + action items",
            "input_schema": {
                "type": "object",
                "properties": {
                    "meeting_id": {"type": "string", "description": "Meeting identifier"},
                    "notes": {"type": "string", "description": "Raw meeting notes or transcript"}
                },
                "required": ["meeting_id", "notes"]
            }
        },
        {
            "name": "todos_add",
            "description": "Add a new todo item",
            "input_schema": {
                "type": "object",
                "properties": {
                    "title": {"type": "string", "description": "Task title"},
                    "description": {"type": "string", "description": "Task description"},
                    "priority": {"type": "string", "enum": ["low", "medium", "high"], "description": "Task priority"},
                    "due_date": {"type": "string", "description": "Due date (YYYY-MM-DD)"}
                },
                "required": ["title"]
            }
        },
        {
            "name": "todos_list",
            "description": "List all todo items with optional filtering",
            "input_schema": {
                "type": "object",
                "properties": {
                    "filter": {"type": "string", "enum": ["all", "completed", "pending", "high_priority"], "description": "Filter type"}
                }
            }
        },
        {
            "name": "todos_complete",
            "description": "Mark a todo item as complete",
            "input_schema": {
                "type": "object",
                "properties": {
                    "todo_id": {"type": "string", "description": "Todo ID"}
                },
                "required": ["todo_id"]
            }
        },
        {
            "name": "todos_prioritize",
            "description": "Change priority of a todo item",
            "input_schema": {
                "type": "object",
                "properties": {
                    "todo_id": {"type": "string", "description": "Todo ID"},
                    "priority": {"type": "string", "enum": ["low", "medium", "high"], "description": "New priority"}
                },
                "required": ["todo_id", "priority"]
            }
        },
        {
            "name": "data_read",
            "description": "Read Excel or CSV file and return data preview",
            "input_schema": {
                "type": "object",
                "properties": {
                    "file_path": {"type": "string", "description": "Path to .xlsx or .csv file"}
                },
                "required": ["file_path"]
            }
        },
        {
            "name": "data_analyze",
            "description": "Perform analysis on data - aggregations, pivots, charts",
            "input_schema": {
                "type": "object",
                "properties": {
                    "file_path": {"type": "string", "description": "Path to data file"},
                    "analysis_type": {"type": "string", "enum": ["aggregate", "pivot", "chart", "clean", "stats"], "description": "Type of analysis"},
                    "parameters": {"type": "object", "description": "Analysis-specific parameters"}
                },
                "required": ["file_path", "analysis_type"]
            }
        },
        {
            "name": "data_write",
            "description": "Write analysis results back to Excel file",
            "input_schema": {
                "type": "object",
                "properties": {
                    "input_file": {"type": "string", "description": "Input file path"},
                    "output_file": {"type": "string", "description": "Output file path"},
                    "data": {"type": "object", "description": "Data to write"}
                },
                "required": ["input_file", "output_file", "data"]
            }
        }
    ]

def process_tool_call(tool_name, tool_input):
    """Route tool calls to appropriate handlers"""
    
    handlers = {
        "slides_generate": lambda inp: slides_tool.generate(inp.get("title"), inp.get("outline"), inp.get("style", "minimal")),
        "slides_edit": lambda inp: slides_tool.edit(inp.get("file_path"), inp.get("action"), inp.get("content")),
        "calendar_read": lambda inp: calendar_tool.read_events(inp.get("date"), inp.get("duration_days", 1)),
        "calendar_create_event": lambda inp: calendar_tool.create_event(inp.get("title"), inp.get("start_time"), inp.get("end_time"), inp.get("description", ""), inp.get("attendees", [])),
        "calendar_find_slots": lambda inp: calendar_tool.find_free_slots(inp.get("duration_minutes"), inp.get("date"), inp.get("attendees", [])),
        "meetings_schedule": lambda inp: meetings_tool.schedule_meeting(inp.get("title"), inp.get("start_time"), inp.get("duration_minutes"), inp.get("attendees"), inp.get("description", "")),
        "meetings_ingest_notes": lambda inp: meetings_tool.ingest_notes(inp.get("meeting_id"), inp.get("notes")),
        "todos_add": lambda inp: todos_tool.add(inp.get("title"), inp.get("description", ""), inp.get("priority", "medium"), inp.get("due_date")),
        "todos_list": lambda inp: todos_tool.list_todos(inp.get("filter", "all")),
        "todos_complete": lambda inp: todos_tool.complete(inp.get("todo_id")),
        "todos_prioritize": lambda inp: todos_tool.prioritize(inp.get("todo_id"), inp.get("priority")),
        "data_read": lambda inp: analysis_tool.read_data(inp.get("file_path")),
        "data_analyze": lambda inp: analysis_tool.analyze(inp.get("file_path"), inp.get("analysis_type"), inp.get("parameters", {})),
        "data_write": lambda inp: analysis_tool.write_results(inp.get("input_file"), inp.get("output_file"), inp.get("data")),
    }
    
    if tool_name not in handlers:
        return {"error": f"Unknown tool: {tool_name}"}
    
    try:
        return handlers[tool_name](tool_input)
    except Exception as e:
        return {"error": str(e)}

@app.route("/api/chat", methods=["POST"])
def chat():
    """Main chat endpoint - receives user message, returns agent response"""
    data = request.json
    user_message = data.get("message", "")
    session_id = data.get("session_id", "default")
    
    if not user_message:
        return jsonify({"error": "Message required"}), 400
    
    # Initialize session if needed
    if session_id not in sessions:
        sessions[session_id] = []
    
    # Add user message to history
    sessions[session_id].append({"role": "user", "content": user_message})
    
    system_prompt = """You are a productivity agent that helps users manage their work through natural language.
        
You have access to tools for:
- Creating and editing PowerPoint presentations
- Managing calendar events
- Scheduling meetings and processing meeting notes
- Managing todo lists
- Analyzing Excel and CSV data

IMPORTANT: For any write operations (creating/editing/deleting), you MUST ask the user to confirm before proceeding.
Format confirmations clearly and wait for user approval.

When using tools:
1. Understand the user's intent
2. Identify which tools are needed
3. For write operations, ask for confirmation first
4. Execute only after user confirms
5. Report results clearly"""

    if LLM_PROVIDER == "lmstudio":
        response_json = call_llm(sessions[session_id], system_prompt)
        assistant_response = response_json["choices"][0]["message"]["content"]
        sessions[session_id].append({"role": "assistant", "content": assistant_response})
        return jsonify({
            "response": assistant_response,
            "tool_calls": [],
            "session_id": session_id
        })

    response = call_llm(sessions[session_id], system_prompt, tools=get_tool_definitions())
    
    # Process response
    assistant_response = response.content[0].text if response.content else ""
    tool_calls_made = []
    
    # Handle tool use in agentic loop
    while response.stop_reason == "tool_use":
        # Extract tool use blocks
        for content_block in response.content:
            if content_block.type == "tool_use":
                tool_name = content_block.name
                tool_input = content_block.input
                tool_use_id = content_block.id
                
                # Process the tool call
                tool_result = process_tool_call(tool_name, tool_input)
                tool_calls_made.append({
                    "tool": tool_name,
                    "input": tool_input,
                    "result": tool_result
                })
                
                # Add assistant response and tool result to messages
                sessions[session_id].append({"role": "assistant", "content": response.content})
                sessions[session_id].append({
                    "role": "user",
                    "content": [{
                        "type": "tool_result",
                        "tool_use_id": tool_use_id,
                        "content": json.dumps(tool_result)
                    }]
                })
        
        # Continue the conversation
        response = client.messages.create(
            model="claude-3-5-sonnet-20241022",
            max_tokens=4096,
            system="""You are a productivity agent that helps users manage their work through natural language.
            
You have access to tools for slides, calendar, meetings, todos, and data analysis.
For write operations, ask for confirmation first before executing.""",
            tools=get_tool_definitions(),
            messages=sessions[session_id]
        )
    
    # Extract final response
    final_response = ""
    for content_block in response.content:
        if hasattr(content_block, 'text'):
            final_response = content_block.text
            break
    
    # Add final assistant response to history
    sessions[session_id].append({"role": "assistant", "content": final_response})
    
    return jsonify({
        "response": final_response,
        "tool_calls": tool_calls_made,
        "session_id": session_id
    })

@app.route("/api/confirm", methods=["POST"])
def confirm_action():
    """Endpoint to confirm a pending action"""
    data = request.json
    session_id = data.get("session_id", "default")
    confirmation = data.get("confirmation", False)
    
    if not confirmation:
        return jsonify({"status": "cancelled"})
    
    # Continue conversation with confirmation
    if session_id in sessions:
        sessions[session_id].append({
            "role": "user",
            "content": "Yes, please proceed with the action."
        })
    
    return jsonify({"status": "confirmed"})

@app.route("/api/health", methods=["GET"])
def health():
    """Health check endpoint"""
    return jsonify({"status": "healthy"})

if __name__ == "__main__":
    app.run(debug=True, port=5000)
