// The dashboard page aggregates summary data so management gets an at-a-glance operational view.
import { MeetingList } from "@/components/meeting-list"; 
import { PageShell } from "@/components/page-shell"; 
import { TaskTable } from "@/components/task-table"; 
import { getMeetings, getTasks } from "@/services/api"; 
import { Meeting, Task } from "@/types"; 
 
function countOverdueTasks(tasks: Task[]) { 
  const today = new Date().toISOString().slice(0, 10); 
  return tasks.filter((task) => task.deadline && task.status.toLowerCase() !== "completed" && task.deadline < today).length; 
} 
 
function StatCard({ label, value }: { label: string; value: number }) { 
  return ( 
    <article className="rounded-2xl border border-slate-200 bg-white p-5 shadow-sm"> 
      <p className="text-sm font-medium text-slate-600">{label}</p> 
      <p className="mt-3 text-3xl font-semibold text-slate-900">{value}</p> 
    </article> 
  ); 
} 
 
export default async function HomePage() { 
  let meetings: Meeting[] = []; 
  let tasks: Task[] = []; 
  let error: string | undefined; 
  try { 
    [meetings, tasks] = await Promise.all([getMeetings(), getTasks()]); 
  } catch { 
    error = "The dashboard could not reach the backend API. Start the FastAPI server and refresh."; 
  } 
  const pendingTasks = tasks.filter((task) => task.status.toLowerCase() !== "completed").length; 
  const completedTasks = tasks.filter((task) => task.status.toLowerCase() === "completed").length; 
  const overdueTasks = countOverdueTasks(tasks); 
  return ( 
    <PageShell title="Dashboard" description="High-level operational view of meetings and actions."> 
      {error ? <div className="rounded-2xl border border-red-200 bg-red-50 p-4 text-sm text-red-700">{error}</div> : null} 
      <section className="grid gap-4 md:grid-cols-2 xl:grid-cols-4"> 
        <StatCard label="Total Meetings" value={meetings.length} /> 
        <StatCard label="Pending Tasks" value={pendingTasks} /> 
        <StatCard label="Completed Tasks" value={completedTasks} /> 
        <StatCard label="Overdue Tasks" value={overdueTasks} /> 
      </section> 
      <section className="grid gap-6 xl:grid-cols-2"> 
        <div className="space-y-4"> 
          <h3 className="text-lg font-semibold text-slate-900">Recent Meetings</h3> 
          <MeetingList meetings={meetings.slice(0, 5)} emptyMessage="No meetings available." /> 
        </div> 
        <div className="space-y-4"> 
          <h3 className="text-lg font-semibold text-slate-900">Recent Tasks</h3> 
          <TaskTable tasks={tasks.slice(0, 5)} emptyMessage="No tasks available." /> 
        </div> 
      </section> 
    </PageShell> 
  ); 
} 
