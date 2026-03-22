// The tasks page is the operational workbench for updating execution status.
import { PageShell } from "@/components/page-shell"; 
import { TaskTable } from "@/components/task-table"; 
import { getTasks } from "@/services/api"; 
import { Task } from "@/types"; 
 
export default async function TasksPage() { 
  let tasks: Task[] = []; 
  let error: string | undefined; 
 
  try { 
    tasks = await getTasks(); 
  } catch { 
    error = "Unable to load tasks. Confirm the backend is running."; 
  } 
 
  return ( 
    <PageShell title="Tasks" description="Track agenda items and update their current execution status."> 
      {error ? <div className="rounded-2xl border border-red-200 bg-red-50 p-4 text-sm text-red-700">{error}</div> : null} 
      <TaskTable tasks={tasks} emptyMessage="No tasks available." enableStatusEdit /> 
    </PageShell> 
  ); 
}
