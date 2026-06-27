# Advanced Usage Examples

## 1. Complete Meeting Workflow

```
User: "Schedule a meeting tomorrow at 2 PM with the marketing team 
(alice@marketing.com, bob@marketing.com) to discuss Q4 campaign strategy"

Agent: "I'll schedule this meeting for you. Please confirm:
- Title: Q4 Campaign Strategy Discussion
- Date/Time: Tomorrow 2 PM - 3 PM
- Attendees: alice@marketing.com, bob@marketing.com
[User clicks Confirm]

Agent: "Meeting scheduled successfully! 

Later...

User: "I just finished the marketing meeting. Here are my notes:
- Discussed 3 potential campaign themes
- Alice suggested focusing on sustainability angle
- Bob will research competitor campaigns
- Decided to launch in early November
- Budget approved at $50K
- Need final creative assets by Oct 15

Please generate a summary and extract action items"

Agent: "
SUMMARY:
The team reviewed Q4 campaign strategy, focusing on sustainability angle 
with a $50K budget and November launch target.

ACTION ITEMS:
- Bob to research competitor campaigns
- Prepare final creative assets by October 15
- Finalize sustainability campaign theme

I'm adding these to your todos:
- [ ] Review competitor campaign research from Bob (high priority)
- [ ] Prepare Q4 creative assets (high priority, due Oct 15)
- [ ] Finalize sustainability campaign angle (medium priority)"
```

## 2. Data Analysis Pipeline

```
User: "I have monthly sales data in C:\data\sales_2024.xlsx. 
I need to:
1. Clean the data (there are missing values and duplicates)
2. Calculate total revenue by region
3. Find the top 5 performing products
4. Create a pivot table by quarter and product category
5. Save all results to a new file called results.xlsx"

Agent: "I'll analyze your sales data. Let me start by reading the file..."

[Shows data preview]

"Data Summary:
- 1,200 rows of sales records
- Columns: Date, Region, Product, Category, Quantity, Revenue, Notes
- Found 45 null values and 12 duplicates

Proceeding with analysis..."

[After confirmation]

"Analysis Complete:

CLEANED DATA:
- Removed 45 null entries and 12 duplicates
- Final dataset: 1,143 clean records

TOP PERFORMING REGIONS BY REVENUE:
1. North: $450,000 (38%)
2. South: $380,000 (32%)
3. East: $220,000 (19%)
4. West: $130,000 (11%)

TOP 5 PRODUCTS:
1. Premium Pro - $280,000
2. Standard Plus - $240,000
3. Basic - $210,000
4. Enterprise - $180,000
5. Starter - $120,000

QUARTERLY BREAKDOWN:
Q1: $280,000
Q2: $310,000
Q3: $325,000
Q4: $265,000 (partial)

Results saved to: C:\data\results.xlsx"
```

## 3. Presentation Generation

```
User: "Create a professional presentation about AI in Healthcare. 
Include these sections:
- Title slide: 'AI in Modern Healthcare'
- Industry Overview (with statistics)
- Key Applications (diagnosis, treatment, drug discovery)
- Challenges & Regulations
- Case Studies (3 examples)
- Future Outlook
- Conclusion with call to action

Use corporate style and make it impressive!"

Agent: "I'll create a comprehensive AI Healthcare presentation for you.

[After confirmation]

Presentation Created Successfully!

File: C:\backend\data\slides\ai-healthcare.pptx
Slides: 10 slides total
- 1 Title slide
- 1 Overview slide
- 3 Application slides
- 1 Challenges slide
- 3 Case study slides
- 1 Conclusion slide

Style: Corporate (Professional blue and gray theme)

You can edit this presentation anytime!"
```

## 4. Complex Todo Management

```
User: "Add these todos from my notes. Prioritize the urgent ones:

PROJECT ALPHA:
- Research market competitors (needs to be done by Friday)
- Schedule meetings with 3 key vendors
- Prepare budget proposal
- Get legal approval on contracts

PROJECT BETA:
- Update database schema (can wait)
- Review team feedback
- Write documentation

PERSONAL:
- Book flight for conference (urgent!)
- Prepare speech slides

Please organize by project and set appropriate priorities"

Agent: "Adding organized todos..."

TODOS ADDED:

🔴 URGENT (High Priority):
- Book flight for conference (personal, due ASAP)
- Research market competitors (Project Alpha, due Friday)
- Get legal approval on contracts (Project Alpha, due Friday)

🟡 IMPORTANT (Medium Priority):
- Prepare budget proposal (Project Alpha)
- Prepare speech slides (Personal)
- Review team feedback (Project Beta)

🟢 CAN WAIT (Low Priority):
- Schedule meetings with 3 vendors (Project Alpha)
- Update database schema (Project Beta)
- Write documentation (Project Beta)

Total: 9 todos added. 3 marked as high priority."

Later...

User: "Mark all 'high priority' items that are complete"

Agent: "Show me completed high priority items:
- ✅ Book flight for conference (completed today)
- ⏳ Research market competitors (pending)
- ⏳ Get legal approval on contracts (pending)

Marking 'Book flight' as complete..."
```

## 5. Calendar Optimization

```
User: "I have a busy week ahead. Help me manage it. 
Find all the gaps in my calendar and suggest optimizations"

Agent: "Analyzing your calendar for the week...

MONDAY:
09:00-10:30: Team Standup
13:00-14:00: Client Call
16:00-17:00: 1:1 with Manager

Free slots: 10:30-13:00 (2.5 hours), 14:00-16:00 (2 hours), After 17:00

TUESDAY:
Conference all day (no gaps)

WEDNESDAY:
10:00-11:30: Design Review
15:00-16:30: Budget Discussion

Free slots: 09:00-10:00 (1 hour), 11:30-15:00 (3.5 hours), After 16:30

THURSDAY:
09:00-12:00: Project Planning
14:00-15:30: Marketing Sync

Free slots: 12:00-14:00 (2 hours), After 15:30

FRIDAY:
09:00-10:00: Weekly Review
14:00-16:00: Strategy Discussion

Free slots: 10:00-14:00 (4 hours), After 16:00

RECOMMENDATIONS:
✓ Schedule deep work on Wednesday 11:30-15:00 (3.5 hours)
✓ Team lunch Wednesday after meeting (15:00-16:00)
✓ Use Friday afternoon for admin tasks (10:00-14:00)
✓ Schedule with Bob for Thursday 12:00-13:00 (1 hour available)"
```

## 6. Multi-step Workflow

```
User: "Help me organize my quarterly review. I need to:
1. Compile performance data from sales.xlsx
2. Create a presentation with results
3. Schedule review meetings with my team
4. Send meeting invites
5. Add preparation tasks to my todo list"

Agent: "I'll help you organize the full quarterly review workflow.
Let me break this down...

STEP 1: Reading your sales data...
[Processes data, creates analysis]

STEP 2: Creating presentation...
[Generates presentation with charts and data]

STEP 3: Ready to schedule meetings?
- Manager 1-on-1: Suggested - Thursday 2 PM (1 hour)
- Team meeting: Suggested - Friday 10 AM (1.5 hours)

Please confirm the dates and attendees...
[User confirms]

STEP 4: Adding preparation tasks...
- [ ] Review performance metrics (high, due tomorrow)
- [ ] Prepare talking points (high, due tomorrow)
- [ ] Gather team feedback (medium, due Wed)
- [ ] Create presentation slides (completed)

✅ COMPLETE! Your quarterly review is organized:
- Presentation: quarterly_review.pptx
- Meetings scheduled and invites sent
- 4 preparation tasks added to todos"
```

## 7. Error Recovery

```
User: "Create a presentation from the outline in my file C:\not_existing.txt"

Agent: "I couldn't find the file: C:\not_existing.txt

Could you please:
1. Verify the file path
2. Provide the outline directly in your message
3. Or upload the file

For example, you can say:
'Create a presentation with these slides: Introduction, Content 1, 
Content 2, Conclusion'"

User: "Sorry, here's the outline:
- Cloud Computing Basics
- Infrastructure Options
- Security Considerations
- Cost Analysis
- Migration Strategy"

Agent: "No problem! Creating presentation now..."
[Successfully generates presentation]
```

## 8. Real-time Adjustments

```
User: "I have a meeting at 3 PM tomorrow. What's my calendar look like?"

Agent: "Tomorrow's schedule:
09:00-10:00: Standup
14:00-15:00: Client call
15:00-16:00: Debrief (CONFLICT with your 3 PM meeting!)

The 3 PM meeting conflicts with your debrief. Would you like to:
1. Reschedule the debrief to 4 PM?
2. Move your 3 PM meeting to 2 PM?
3. Keep both and handle the conflict?"

User: "Move the 3 PM meeting to 2 PM instead"

Agent: "Done! Your updated schedule:
09:00-10:00: Standup
14:00-15:00: Your 3 PM meeting (rescheduled to 2 PM)
15:00-16:00: Debrief
16:00: Free"
```

---

These examples show the agent handling complex, multi-step workflows with user interaction and confirmation at each step.
