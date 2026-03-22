# Axiom MOM Task Tracker - Client Presentation and User Guide 
 
## 1. What This Product Does 
 
Axiom MOM Task Tracker helps a company convert Minutes of Meeting (MOM) documents into tasks that can be tracked, updated, and reviewed later. 
 
In simple words: 
- You upload one MOM Word file 
- The system reads the agenda table 
- Each agenda row becomes one task 
- Tasks can be viewed, updated, and followed up from the dashboard 
 
## 2. Where Client Can Use It 
 
This product is useful in places where meetings create action items, for example: 
- Manufacturing plants 
- Production review meetings 
- Quality meetings 
- Maintenance review meetings 
- Management follow-up meetings 
 
## 3. Main Features 
 
- Upload MOM `.docx` file 
- Automatically create tasks from agenda rows 
- View all meetings 
- View all tasks 
- Update task status 
- Check pending, completed, and overdue tasks 
- Keep meeting history for future reference 
 
## 4. Product Installation and Setup 
 
### Option A: Local Testing Setup 
 
1. Install Python on the server or laptop. 
2. Install Node.js on the same machine. 
3. Open the project folder. 
4. Start backend: 
 
```bash 
python -m pip install -r backend/requirements.txt 
uvicorn backend.app.main:app --reload 
``` 
 
5. Start frontend: 
 
```bash 
cd frontend 
npm install 
npm run dev 
``` 
 
6. Open browser: 
- Frontend: `http://localhost:3000` 
- Backend docs: `http://127.0.0.1:8000/docs` 
 
### Option B: Company Deployment Setup 
 
1. Create database in Supabase. 
2. Deploy backend to Railway. 
3. Deploy frontend to Vercel. 
4. Add environment values from `.env.example`. 
5. Verify one sample MOM upload. 
 
Full deployment steps are in `docs/deployment.md`.
 
## 5. How Users Will Use the Product 
 
### Step 1: Open Dashboard 
 
The dashboard shows: 
- Total meetings 
- Pending tasks 
- Completed tasks 
- Overdue tasks 
 
This gives management a quick summary. 
 
### Step 2: Upload MOM Document 
 
1. Open the Meetings page. 
2. Click the upload section. 
3. Select a MOM `.docx` file. 
4. Upload the file. 
 
What happens next: 
- System validates the file type 
- System reads the agenda table 
- One meeting entry is created 
- Multiple tasks are created from the agenda rows 
 
### Step 3: View Meetings 
 
On the Meetings page the user can see: 
- Meeting title 
- Meeting date 
- Number of tasks 
 
User can click a meeting to open its task list. 
 
### Step 4: View and Update Tasks 
 
On the Tasks page the user can see: 
- Agenda number 
- Task description 
- Owner 
- Deadline 
- Status 
 
Allowed status values: 
- Pending 
- In Progress 
- Completed 
- Blocked 
 
To update task status: 
1. Open Tasks page 
2. Select the new status from dropdown 
3. System saves the change automatically 
 
### Step 5: Users Page 
 
The Users page is for viewing people in the system. This is helpful for department-based task ownership and future admin features. 
 
## 6. MOM File Format Rules 
 
The MOM Word file must be in `.docx` format and should contain an agenda table with these columns: 
- No 
- Point Discussed and Decision Taken 
- Action By Whom 
- Date 
- Follow up By 
- Completed On 
 
If the format changes too much, the parser may not detect the table correctly.
 
## 7. Common Errors and What To Do 
 
### Error: File upload failed 
Cause: file is not `.docx` or backend is not reachable. 
What to do: 
- Confirm the file is a real `.docx` Word file 
- Check backend is running 
- Try again from the Meetings page 
 
### Error: No tasks were created 
Cause: MOM table is empty or headers do not match expected format. 
What to do: 
- Open the Word file 
- Check the agenda table is present 
- Check all column names match the expected template 
- Upload again 
 
### Error: Task status not updating 
Cause: backend API issue or network problem. 
What to do: 
- Refresh the Tasks page 
- Confirm backend URL is correct in frontend settings 
- Check backend logs for API errors 
 
### Error: Frontend page not opening 
Cause: frontend server is not running or deployment URL issue. 
What to do: 
- Check Vercel deployment status or local `npm run dev` 
- Confirm browser is using the correct URL 
 
### Error: Backend not opening 
Cause: missing Python package, wrong environment variable, or port issue. 
What to do: 
- Run `python -m pip install -r backend/requirements.txt` 
- Start backend again 
- Check `DATABASE_URL` value 
- Open `http://127.0.0.1:8000/docs` to test API 
 
### Error: Database connection failed 
Cause: wrong Supabase credentials or network restriction. 
What to do: 
- Check `DATABASE_URL` carefully 
- Confirm Supabase project is active 
- Check password, host, and SSL mode 
 
### Error: CORS or browser API error 
Cause: frontend domain is not allowed by backend settings. 
What to do: 
- Add the real Vercel frontend URL in backend CORS settings 
- Redeploy backend
 
## 8. Daily Working Flow for Client Team 
 
1. Conduct meeting 
2. Prepare MOM in approved template 
3. Upload MOM in the system 
4. Review created tasks 
5. Assign owners and monitor deadlines 
6. Update task status during follow-up meetings 
7. Use dashboard for management review 
 
## 9. What Client Will Get From This Product 
 
- Less manual task entry 
- Better follow-up on action items 
- Central record of meetings and tasks 
- Faster review of pending and overdue work 
- Better accountability across departments 
 
## 10. Final Simple Message for Client 
 
This product is ready for user testing. Once it is deployed and connected to Supabase, your team can start uploading MOM files, tracking tasks, and reviewing follow-up actions from one simple dashboard. 
