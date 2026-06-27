# ❓ Productivity Agent - FAQ & Troubleshooting

## 🚀 Installation & Setup

### Q: How long does setup take?
**A:** About 5 minutes if you already have Python and Node.js installed. See QUICKSTART.md for exact steps.

### Q: What are the prerequisites?
**A:** 
- Python 3.8 or higher
- Node.js 16 or higher
- npm package manager
- Anthropic API key (free at console.anthropic.com)

### Q: Where do I get an API key?
**A:** 
1. Go to https://console.anthropic.com/
2. Sign up or log in
3. Navigate to "API Keys"
4. Click "Create Key"
5. Copy the key (starts with `sk-ant-`)
6. Add to `backend/.env` as `ANTHROPIC_API_KEY=your_key`

### Q: Can I use this without an API key?
**A:** No. You need a valid Anthropic API key to use Claude AI. However, setting up the key is free.

---

## 🔧 Running the Application

### Q: How do I start the backend?
**A:**
```bash
cd backend
python app.py
```
You should see: `* Running on http://127.0.0.1:5000`

### Q: How do I start the frontend?
**A:**
```bash
cd frontend
npm start
```
Browser will open automatically at `http://localhost:3000`

### Q: Do I need two terminals?
**A:** Yes. One for backend (`python app.py`) and one for frontend (`npm start`). You can't run both in the same terminal.

### Q: Can I run them in the background?
**A:** Yes, but keep them running while using the app. For production deployment, use a process manager like PM2 or systemd.

---

## ❌ Common Errors & Solutions

### "Connection refused" / "Cannot connect to backend"

**Problem:** Frontend can't reach Flask server

**Solutions:**
1. ✅ Make sure Flask is running (`python app.py` in backend folder)
2. ✅ Check Flask is on port 5000 (should show in console)
3. ✅ Check port 5000 isn't blocked by firewall
4. ✅ Try http://localhost:5000/api/health in browser (should return {"status": "healthy"})

---

### "API key not found" / "401 Unauthorized"

**Problem:** Anthropic API key is missing or invalid

**Solutions:**
1. ✅ Check `backend/.env` exists
2. ✅ Verify `ANTHROPIC_API_KEY=your_key` is in .env
3. ✅ Make sure key starts with `sk-ant-`
4. ✅ Key must be valid (test at console.anthropic.com)
5. ✅ Don't wrap key in quotes
6. ✅ Restart Flask after editing .env

---

### "CORS error" / "Blocked by CORS"

**Problem:** Browser blocking requests from frontend to backend

**Solutions:**
1. ✅ CORS should be enabled by default in app.py
2. ✅ Make sure frontend is on port 3000
3. ✅ Make sure backend is on port 5000
4. ✅ Check Flask shows CORS enabled on startup
5. ✅ Restart Flask if you edited the code

---

### "Port 5000 already in use" / "Address already in use"

**Problem:** Another process is using port 5000

**Solutions:**
1. ✅ Kill existing process:
   - Windows: `netstat -ano | findstr :5000` then `taskkill /PID <pid> /F`
   - Mac/Linux: `lsof -i :5000` then `kill -9 <pid>`
2. ✅ Or change port in app.py: `app.run(debug=True, port=5001)`

---

### "Port 3000 already in use"

**Problem:** Another process using port 3000

**Solutions:**
1. ✅ Kill React development server from previous run
2. ✅ Close all browser windows with the app
3. ✅ Wait 30 seconds and try again
4. ✅ Restart your terminal

---

### "npm: command not found"

**Problem:** Node.js/npm not installed

**Solutions:**
1. ✅ Install Node.js from https://nodejs.org (includes npm)
2. ✅ Verify installation: `node --version` and `npm --version`
3. ✅ Restart terminal after installing

---

### "python: command not found" / "python3: command not found"

**Problem:** Python not installed or not in PATH

**Solutions:**
1. ✅ Install Python from https://python.org
2. ✅ Check "Add Python to PATH" during installation
3. ✅ Verify: `python --version`
4. ✅ Restart terminal

---

### "ModuleNotFoundError: No module named 'flask'"

**Problem:** Python dependencies not installed

**Solutions:**
1. ✅ Navigate to backend folder
2. ✅ Run: `pip install -r requirements.txt`
3. ✅ Wait for installation to complete
4. ✅ Try running Flask again

---

### "Database is locked" / "sqlite3.OperationalError"

**Problem:** Database being accessed by multiple processes

**Solutions:**
1. ✅ Close all running instances of the app
2. ✅ Delete `backend/data/productivity.db` (will be recreated)
3. ✅ Start fresh: `python app.py`
4. ✅ Database auto-initializes

---

### "File not found" / "No such file or directory"

**Problem:** Tool trying to access file that doesn't exist

**Solutions:**
1. ✅ Use absolute paths (e.g., `C:\Users\...\file.xlsx`)
2. ✅ Make sure file exists before referencing it
3. ✅ Check file path spelling carefully
4. ✅ Use forward slashes in paths: `C:/Users/name/file.xlsx`

---

## 💬 Usage Questions

### Q: How do I create a presentation?
**A:** Say something like:
```
"Create a PowerPoint presentation about productivity tools 
with sections for Time Management, Collaboration, and Analytics"
```
Then confirm when asked.

### Q: How do I add a todo?
**A:** Say:
```
"Add a todo to buy groceries"
```
Or multiple:
```
"Add these todos:
- Finish the report (high priority, due Friday)
- Schedule meeting with John
- Review budget proposal"
```

### Q: Can I see my calendar?
**A:** Yes, ask:
```
"Show me my calendar for today"
"What do I have scheduled tomorrow?"
"Find a free 30-minute slot on Wednesday afternoon"
```

### Q: How do I analyze data?
**A:** Provide file path:
```
"Analyze my sales data in C:\data\sales.csv
Clean the data and calculate totals by region"
```

### Q: What if the AI makes a mistake?
**A:** The confirmation dialog lets you cancel:
1. Agent proposes action
2. You see confirmation dialog
3. Review the details
4. Click Cancel to reject
5. Start over with clearer instructions

---

## 🔒 Security & Safety

### Q: Is my data secure?
**A:** 
- Data stored locally on your computer
- API key stored in `.env` file (never exposed)
- No data sent to external servers except API calls
- Each request goes through Claude API

### Q: Do I need to worry about accidentally deleting something?
**A:** No! Every write action requires explicit confirmation:
1. You make a request
2. Agent shows what it will do
3. You must click "Confirm"
4. Only then is action executed

### Q: Can I undo actions?
**A:** Some actions can be undone:
- Todos: Mark as incomplete
- Calendar: Delete event
- Files: Keep backups
- Database: Reset by deleting productivity.db

---

## ⚙️ Performance & Optimization

### Q: Why is it slow sometimes?
**A:** 
- First request takes longer (Claude API latency)
- Large file analysis takes time
- Network connection speed matters
- Try again if first request is slow

### Q: Can I speed it up?
**A:**
- Faster internet = faster responses
- Close other applications
- Restart Flask periodically
- Clear browser cache

### Q: Does it use a lot of memory?
**A:** 
- No, quite lightweight
- Frontend: ~100MB
- Backend: ~200MB
- Database: Grows with usage

---

## 📁 File & Storage

### Q: Where are my files stored?
**A:**
- Presentations: `backend/data/slides/*.pptx`
- Calendar: `backend/data/calendar_events.json`
- Todos: `backend/data/productivity.db`
- Meeting notes: `backend/data/meetings/*.json`
- Analysis: `backend/data/analysis/*`

### Q: Can I backup my data?
**A:** Yes! Copy the entire `backend/data/` folder

### Q: How do I reset everything?
**A:**
```bash
cd backend/data
rm productivity.db calendar_events.json
rm slides/*.pptx meetings/*.json analysis/*
```
Or just delete individual files as needed.

### Q: Can I export my todos?
**A:** 
- Todos are in SQLite database
- You can open with DB Browser for SQLite
- Or ask the agent: "Export my todos"

---

## 🛠️ Customization

### Q: Can I change the app colors?
**A:** Yes! Edit `frontend/src/App.css`:
```css
background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
```

### Q: Can I add more presentation styles?
**A:** Yes! Edit `backend/tools/slides.py`:
```python
self.styles = {
    "my_style": {"bg_color": RGBColor(r,g,b), "accent_color": RGBColor(r,g,b)}
}
```

### Q: Can I add new tools?
**A:** Yes! Create a new file in `backend/tools/` and add to `app.py`

### Q: Can I change port numbers?
**A:** 
- Backend: Edit line in `app.py`: `app.run(port=5001)`
- Frontend: `npm start` uses port 3000 by default, can change in `.env`

---

## 🐛 Debugging

### Q: How do I see error messages?
**A:** Check the terminal where Flask/npm is running - errors appear there

### Q: How do I enable debug mode?
**A:** Already enabled! Flask runs with `debug=True`

### Q: How do I see what the AI is doing?
**A:** Check terminal - you'll see:
- Tool calls
- Input/output
- Errors
- API responses

### Q: Can I see the conversation history?
**A:** 
- Chat shows all messages in UI
- Session stored in memory
- Persists during conversation
- Clears on page refresh

---

## 📚 Learning & Examples

### Q: Where are the examples?
**A:** Check `EXAMPLES.md` - has 8 real-world scenarios

### Q: Can I see the code?
**A:** All source code is in the project files and well-commented

### Q: Where's the API documentation?
**A:** See `README.md` section "API Endpoints"

### Q: Can I modify the code?
**A:** Yes! All source code is yours to modify and extend

---

## 🚀 Advanced Topics

### Q: How do I deploy this?
**A:** 
- Backend: Use Heroku, AWS, or any Python host
- Frontend: Use Netlify, Vercel, or AWS S3
- See `IMPLEMENTATION.md` for deployment guide

### Q: Can I use a different LLM?
**A:** Yes! Replace `anthropic` with OpenAI or other provider in `app.py`

### Q: How do I add authentication?
**A:** Add Flask-Login or JWT middleware to `app.py`

### Q: How do I make this multi-user?
**A:** 
1. Add user authentication
2. Add user ID to session
3. Filter data by user in database queries

---

## 📞 Still Need Help?

1. **Check** QUICKSTART.md (setup issues)
2. **Check** EXAMPLES.md (usage examples)
3. **Check** IMPLEMENTATION.md (technical details)
4. **Check** README.md (comprehensive guide)
5. **Look** at error message in terminal
6. **Try** restarting the app
7. **Try** deleting `backend/data/productivity.db` to reset

---

## 🎯 Quick Checklist If Something's Broken

```
✓ Is Flask running? (terminal should show port 5000)
✓ Is React running? (terminal should show port 3000)
✓ Is API key in .env? (starts with sk-ant-)
✓ Is API key valid? (test at console.anthropic.com)
✓ Can you access localhost:5000/api/health? (browser)
✓ Any error in Flask terminal? (check console)
✓ Any error in React terminal? (check console)
✓ Tried restarting both? (stop and start again)
✓ Tried clearing browser cache? (Ctrl+Shift+Delete)
```

If you've checked all these, try:
1. Delete `backend/data/productivity.db`
2. Restart Flask
3. Try again

---

## ✨ Tips & Tricks

### Tip 1: Use Clear Language
❌ "make a doc"
✅ "Create a presentation about quarterly sales with sections for Q1, Q2, Q3, Q4"

### Tip 2: Be Specific with Dates
❌ "Add a meeting tomorrow"
✅ "Schedule a meeting tomorrow at 2 PM with john@example.com about Q4 planning"

### Tip 3: Use Files with Full Paths
❌ "Analyze sales data"
✅ "Analyze C:\Users\John\Documents\sales_2024.csv"

### Tip 4: Confirm Before Clicking
Take a moment to review the confirmation dialog before clicking "Confirm"

### Tip 5: Check Terminal for Debugging
If something seems wrong, check the Flask and React terminals for error messages

---

## 🎉 You're All Set!

If you've read through this and still have questions, check the main documentation files. If you find a bug, feel free to modify the code - it's yours!

Happy productivity! 🚀

---

**Last updated:** 2024
**Version:** 1.0
**Status:** Production Ready
