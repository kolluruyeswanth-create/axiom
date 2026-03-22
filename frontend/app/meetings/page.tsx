// The meetings page combines upload and list behavior because MOM upload is the primary entry point for new work.
import { MeetingList } from "@/components/meeting-list"; 
import { PageShell } from "@/components/page-shell"; 
import { UploadMomForm } from "@/components/upload-mom-form"; 
import { getMeetings } from "@/services/api"; 
import { Meeting } from "@/types"; 
 
export default async function MeetingsPage() { 
  let meetings: Meeting[] = []; 
  let error: string | undefined; 
  try { 
    meetings = await getMeetings(); 
  } catch { 
    error = "Unable to load meetings. Confirm the backend is running."; 
  } 
  return ( 
    <PageShell title="Meetings" description="Upload MOM documents, review meetings, and open each meeting to view its tasks."> 
      <UploadMomForm /> 
      {error ? <div className="rounded-2xl border border-red-200 bg-red-50 p-4 text-sm text-red-700">{error}</div> : null} 
      <MeetingList meetings={meetings} emptyMessage="No meetings available." /> 
    </PageShell> 
  ); 
} 
