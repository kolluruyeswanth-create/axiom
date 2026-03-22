// This reusable table keeps meeting list rendering consistent across dashboard and meetings pages.
import Link from "next/link"; 
 
import { Meeting } from "@/types"; 
 
type MeetingListProps = { 
  meetings: Meeting[]; 
  emptyMessage: string; 
}; 
 
export function MeetingList({ meetings, emptyMessage }: MeetingListProps) { 
  return ( 
    <div className="overflow-hidden rounded-2xl border border-slate-200 bg-white"> 
      <div className="overflow-x-auto"> 
        <table className="min-w-full divide-y divide-slate-200 text-sm"> 
          <thead className="bg-slate-50 text-left text-slate-600"> 
            <tr> 
              <th className="px-4 py-3 font-semibold">Meeting Title</th> 
              <th className="px-4 py-3 font-semibold">Date</th> 
              <th className="px-4 py-3 font-semibold">Tasks Count</th> 
            </tr> 
          </thead> 
          <tbody className="divide-y divide-slate-200"> 
            {meetings.length === 0 ? ( 
              <tr><td colSpan={3} className="px-4 py-6 text-center text-slate-600">{emptyMessage}</td></tr> 
            ) : ( 
              meetings.map((meeting) => ( 
                <tr key={meeting.id} className="hover:bg-slate-50"> 
                  <td className="px-4 py-4 font-medium text-slate-900"> 
                    <Link href={`/meetings/${meeting.id}`} className="text-slate-900 hover:text-sky-700"> 
                      {meeting.title} 
                    </Link> 
                  </td> 
                  <td className="px-4 py-4 text-slate-600">{meeting.meeting_date}</td> 
                  <td className="px-4 py-4 text-slate-600">{meeting.tasks.length}</td> 
                </tr> 
              )) 
            )} 
          </tbody> 
        </table> 
      </div> 
    </div> 
  ); 
}
