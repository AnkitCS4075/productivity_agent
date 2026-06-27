# Productivity Agent - Quick Start Guide

## 5-Minute Setup

### Step 1: Backend Setup (3 minutes)

```bash
cd backend

# Create virtual environment
python -m venv venv

# Activate it
venv\Scripts\activate  # Windows
# or
source venv/bin/activate  # macOS/Linux

# Install dependencies
pip install -r requirements.txt

# Create .env file with your API key
copy .env.example .env
# Edit .env and add your ANTHROPIC_API_KEY
```

### Step 2: Frontend Setup (2 minutes)

In a NEW terminal:

```bash
cd frontend

# Install dependencies
npm install

# Start development server
npm start
```

### Step 3: Run Backend

Back in the original terminal:

```bash
python app.py
```

You should see:
```
 * Running on http://127.0.0.1:5000
```

### Step 4: Open in Browser

Frontend will automatically open at `http://localhost:3000`

## 🎬 Try These Commands

1. **Create a Presentation:**
   ```
   "Create a PowerPoint presentation about productivity tools. 
   Include sections for: Time Management, Task Tracking, Collaboration, and Analytics"
   ```

2. **Add Todos:**
   ```
   "Add these tasks to my todo list:
   - Review Q4 budget proposal (high priority, due Friday)
   - Schedule follow-up with design team
   - Prepare presentation slides"
   ```

3. **Analyze Data:**
   ```
   "I have a file at C:\data\sales.csv. 
   Please analyze it: clean the data, calculate totals by region, 
   and create a pivot table by product"
   ```

4. **Check Calendar:**
   ```
   "Show me today's calendar and find a 1-hour meeting slot this afternoon"
   ```

## 🔑 Getting Your API Key

1. Go to https://console.anthropic.com/
2. Sign up or log in
3. Navigate to "API Keys" 
4. Create a new key
5. Copy it to your `.env` file

## ⚠️ Common Issues

**"Connection refused" error?**
- Make sure both backend and frontend are running
- Backend: `python app.py` should show Flask running on port 5000
- Check firewall isn't blocking localhost

**"API key not found" error?**
- Make sure you added it to `.env` in the backend folder
- The key should start with `sk-ant-`

**React app not opening?**
- Check port 3000 isn't in use
- Try: `npm start` in frontend folder

## 📦 Project Structure

```
productivity_agent/
├── backend/          ← Python Flask server
│   ├── app.py
│   ├── tools/        ← Implementation of each capability
│   └── data/         ← Databases & files storage
└── frontend/         ← React UI
    ├── public/
    └── src/
        ├── components/
        └── App.js
```

## 🎯 What You Can Do

- **Slides**: Create presentations from text, edit them
- **Calendar**: View agenda, find free slots, create events
- **Meetings**: Schedule with attendees, process notes
- **Todos**: Add, list, complete, prioritize tasks
- **Data**: Analyze Excel/CSV files, create pivots & charts

Every action requires your confirmation before execution!

## 🆘 Need Help?

Check the main README.md for detailed documentation and examples.

Good luck! 🚀
