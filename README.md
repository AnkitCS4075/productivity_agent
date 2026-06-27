# Productivity Agent

A conversational tool-calling agent that turns natural-language requests into concrete actions across slides, calendar, meetings, todos, and Excel data analysis.

## 🎯 Features

### Slides
- Generate new PowerPoint presentations from outlines
- Edit existing decks (add slides, reorder, restyle)
- Apply predefined templates (minimal, corporate, creative)

### Calendar
- Read calendar events for specific dates or ranges
- Create new events with attendees
- Find free time slots for meetings
- Schedule meetings with automatic invite generation

### Meetings
- Schedule meetings with multiple attendees
- Ingest and process meeting notes/transcripts
- Automatically generate summaries and action items
- Push action items to todos

### Todos
- Add, list, complete, and prioritize tasks
- Filter by status (pending, completed, high-priority)
- Parse tasks from meeting notes
- Single source of truth for all tasks

### Data Analysis
- Read Excel (.xlsx) and CSV files
- Clean and prepare messy data
- Perform aggregations, pivots, and statistical analysis
- Generate charts and visualizations
- Write results back to Excel

## 🏗️ Architecture

```
Frontend (React)          Backend (Python + Flask)     Storage
┌─────────────────┐      ┌──────────────────────┐     ┌─────────┐
│   Chat UI       │◄────►│  LLM Agent (Claude)  │◄───►│ SQLite  │
│   Components    │      │  + Tool Orchestrator │     │ JSON    │
│   Results Panel │      │                      │     │ Files   │
└─────────────────┘      │  Tools:              │     └─────────┘
                         │  - Slides            │
                         │  - Calendar          │
                         │  - Meetings          │
                         │  - Todos             │
                         │  - Data Analysis     │
                         └──────────────────────┘
```

## 🚀 Getting Started

### Prerequisites

- Python 3.8+
- Node.js 16+
- npm
- Anthropic API key

### Backend Setup

1. Navigate to backend directory:
   ```bash
   cd backend
   ```

2. Create a virtual environment:
   ```bash
   python -m venv venv
   source venv/Scripts/activate  # On Windows
   # or
   source venv/bin/activate  # On macOS/Linux
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

4. Create `.env` file:
   ```bash
   cp .env.example .env
   ```

5. Add your Anthropic API key to `.env`:
   ```
   ANTHROPIC_API_KEY=your_api_key_here
   ```

6. Run the Flask server:
   ```bash
   python app.py
   ```
   The backend will start at `http://localhost:5000`

### Frontend Setup

1. In a new terminal, navigate to frontend directory:
   ```bash
   cd frontend
   ```

2. Install dependencies:
   ```bash
   npm install
   ```

3. Start the development server:
   ```bash
   npm start
   ```
   The frontend will open at `http://localhost:3000`

## 💬 Usage Examples

### Create a Presentation
```
"Create a PowerPoint presentation about machine learning with sections for 
overview, applications, challenges, and future directions. Use the corporate style."
```

### Schedule a Meeting
```
"Schedule a team meeting tomorrow at 2 PM for one hour with john@example.com and 
sarah@example.com. Topic: Q4 planning discussion"
```

### Add Todos from Notes
```
"I just had a meeting. Here are the notes:
- John will prepare the budget report
- Sarah needs to review the design mockups
- I need to send client feedback by Friday
- Follow up with marketing about campaign timeline

Please extract and add these as todos"
```

### Analyze Data
```
"I have a file 'sales_data.csv'. Can you:
1. Clean the data (remove nulls, duplicates)
2. Calculate total sales by region
3. Create a pivot table by quarter and product
4. Generate summary statistics"
```

### Manage Calendar
```
"Show me my schedule for tomorrow. Find a 30-minute slot in the afternoon 
when both alice@example.com and bob@example.com are available."
```

## 🔄 Workflow: Confirmation Flow

Every write action follows this pattern:

1. **User Request** → Natural language input
2. **LLM Analysis** → Agent understands intent and identifies needed tools
3. **Confirmation** → Agent asks user to confirm before proceeding
4. **User Approval** → User reviews and clicks "Confirm"
5. **Execution** → Tools perform deterministic actions
6. **Results** → Clear feedback and results display

## 📁 Project Structure

```
productivity_agent/
├── backend/
│   ├── app.py                 # Main Flask application
│   ├── database.py            # Database initialization
│   ├── requirements.txt       # Python dependencies
│   ├── .env.example           # Environment variables template
│   ├── tools/
│   │   ├── slides.py          # PowerPoint generation
│   │   ├── calendar.py        # Calendar management
│   │   ├── meetings.py        # Meeting scheduling
│   │   ├── todos.py           # Todo management
│   │   └── data_analysis.py   # Excel/CSV analysis
│   └── data/
│       ├── productivity.db    # SQLite database
│       ├── slides/            # Generated presentations
│       ├── meetings/          # Meeting notes
│       └── analysis/          # Analysis results
├── frontend/
│   ├── public/
│   │   └── index.html         # HTML template
│   ├── src/
│   │   ├── App.js             # Main React component
│   │   ├── App.css            # Main styles
│   │   ├── index.js           # Entry point
│   │   └── components/
│   │       ├── ChatMessage.js
│   │       ├── InputBox.js
│   │       ├── ConfirmationDialog.js
│   │       └── ResultsPanel.js
│   └── package.json           # npm dependencies
└── README.md                  # This file
```

## 🛠️ Tool Implementation Details

### Slides Tool
- Uses `python-pptx` for deterministic slide generation
- Three predefined styles: minimal, corporate, creative
- Support for adding, reordering, and restyling slides

### Calendar Tool
- Stores events in JSON file for persistence
- Business hours: 9 AM - 6 PM
- Automatic free slot detection

### Meetings Tool
- Extracts action items from notes using keyword matching
- Generates summaries from raw transcripts
- Integrates with todo system for action tracking

### Todos Tool
- SQLite database for persistence
- Filtering by status and priority
- Due date tracking and prioritization

### Data Analysis Tool
- Pandas for data manipulation
- Openpyxl for Excel operations
- Operations: aggregation, pivots, statistics, cleaning
- Safe numerical operations (no LLM hallucination)

## 🔐 Safety & Confirmation

- **All write operations require explicit user confirmation**
- LLM can only suggest actions, not execute them directly
- Tools validate inputs before execution
- Error handling with clear user feedback
- No data loss - all operations are logged

## 🚨 API Endpoints

### POST /api/chat
Send a message to the agent
```json
{
  "message": "Create a todo about finishing the report",
  "session_id": "session_123"
}
```

Response:
```json
{
  "response": "I'll add that to your todos...",
  "tool_calls": [],
  "session_id": "session_123"
}
```

### POST /api/confirm
Confirm a pending action
```json
{
  "session_id": "session_123",
  "confirmation": true
}
```

### GET /api/health
Health check endpoint

## 🎨 Customization

### Add New Tool

1. Create a new file in `backend/tools/`:
   ```python
   class MyTool:
       def execute(self, **kwargs):
           # Implementation
           pass
   ```

2. Add tool definition to `get_tool_definitions()` in `app.py`

3. Add handler in `process_tool_call()` in `app.py`

### Modify Styles

Edit the style configurations in `backend/tools/slides.py`:
```python
self.styles = {
    "my_style": {"bg_color": RGBColor(r, g, b), "accent_color": RGBColor(r, g, b)}
}
```

## 🐛 Troubleshooting

### Backend Connection Error
- Check that Flask server is running on port 5000
- Verify CORS settings in `app.py`

### API Key Issues
- Ensure `.env` file has valid `ANTHROPIC_API_KEY`
- Never commit `.env` to version control

### Database Errors
- Delete `data/productivity.db` to reset database
- Ensure `data/` directory has write permissions

### File Not Found
- Check file paths in requests match your system
- Use absolute paths for better reliability

## 📈 Future Enhancements

- Email integration for meeting invites
- Google Calendar/Outlook sync
- Slack integration for notifications
- Advanced NLP for better note parsing
- Custom analysis templates
- User authentication and multi-user support
- Data visualization dashboard

## 📝 License

MIT License

## 🤝 Contributing

Feel free to extend this project with additional tools and features!

---

**Built with ❤️ using Claude AI, Flask, and React**
