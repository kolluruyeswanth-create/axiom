# Architecture Notes

## Phase 1

- Admin uploads a MOM `.docx` document
- Backend parses agenda rows into tasks
- Meetings and tasks are stored in a relational database
- Dashboard displays meetings and tasks
- Tasks can be updated over time
- Meeting history is retained for 2 to 3 years

## Planned Deployment

- Frontend: Vercel
- Backend: Railway
- Database: Supabase PostgreSQL

## Parsing Assumption

The MOM document includes a table with these columns:

- No
- Point Discussed and Decision Taken
- Action By Whom
- Date
- Follow up By
- Completed On

Each data row becomes one task linked to one meeting.
