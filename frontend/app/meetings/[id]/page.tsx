// The meeting detail page shows tasks in meeting context so users can review one MOM at a time.
import Link from "next/link"; 
 
import { PageShell } from "@/components/page-shell"; 
import { TaskTable } from "@/components/task-table"; 
import { getMeeting } from "@/services/api"; 
import { Meeting } from "@/types"; 
 
type MeetingDetailsPageProps = { 
  params: any;
}; 
 
export default async function MeetingDetailsPage({ params }: MeetingDetailsPageProps) { 
  const { id } = await params;
  let meeting: Meeting | null = null; 
  let error: string | undefined; 
  try { 
    meeting = await getMeeting(Number(id)); 
  } catch { 
    error = "Unable to load the selected meeting."; 
  } 
  return ( 
    <PageShell title={meeting?.title ?? "Meeting Details"} description="Review tasks created from the selected MOM document."> 
      <Link href="/meetings" className="inline-flex rounded-xl border border-slate-300 bg-white px-4 py-2 text-sm font-medium text-slate-700 hover:bg-slate-50">Back to Meetings</Link> 
      {error ? <div className="rounded-2xl border border-red-200 bg-red-50 p-4 text-sm text-red-700">{error}</div> : null} 
      {meeting ? ( 
        <section className="space-y-6"> 
          <div className="rounded-2xl border border-slate-200 bg-white p-5 text-sm text-slate-600 shadow-sm"> 
            <p>Meeting Date: {meeting.meeting_date}</p> 
            <p>Venue: {meeting.venue ?? "-"}</p> 
            <p>Reference No: {meeting.reference_no ?? "-"}</p> 
          </div> 
          <TaskTable tasks={meeting.tasks} emptyMessage="No tasks found for this meeting." /> 
        </section> 
      ) : null} 
    </PageShell> 
  ); 
} 
