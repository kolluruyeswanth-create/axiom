// The task table handles task display and inline status updates because that is the main daily workflow.
"use client"; 
 
import { useState } from "react"; 
 
import { StatusBadge } from "@/components/status-badge"; 
import { updateTaskStatus } from "@/services/api"; 
import { Task } from "@/types"; 
 
const statusOptions = ["Pending", "In Progress", "Completed", "Blocked"]; 
 
type TaskTableProps = { 
  tasks: Task[]; 
  emptyMessage: string; 
  enableStatusEdit?: boolean; 
}; 
 
function getCompletedOn(status: string, currentValue: string | null) { 
  if (status === "Completed") { 
    return currentValue ?? new Date().toISOString().slice(0, 10); 
  } 
  return null; 
} 
 
export function TaskTable({ tasks, emptyMessage, enableStatusEdit = false }: TaskTableProps) { 
  const [rows, setRows] = useState(tasks); 
  const [savingId, setSavingId] = useState<number | null>(null); 
  const [error, setError] = useState<string | null>(null); 
 
  async function handleStatusChange(task: Task, nextStatus: string) { 
    setSavingId(task.id); 
    setError(null); 
    try { 
      const updatedTask = await updateTaskStatus(task.id, { 
        status: nextStatus, 
        completed_on: getCompletedOn(nextStatus, task.completed_on), 
      }); 
      setRows((current) => current.map((row) => (row.id === task.id ? updatedTask : row))); 
    } catch (updateError) { 
      setError(updateError instanceof Error ? updateError.message : "Failed to update task."); 
    } finally { 
      setSavingId(null); 
    } 
  } 
 
  return ( 
    <div className="space-y-4"> 
      {error ? <div className="rounded-xl border border-red-200 bg-red-50 p-3 text-sm text-red-700">{error}</div> : null} 
      <div className="overflow-hidden rounded-2xl border border-slate-200 bg-white"> 
        <div className="overflow-x-auto"> 
          <table className="min-w-full divide-y divide-slate-200 text-sm"> 
            <thead className="bg-slate-50 text-left text-slate-600"><tr><th className="px-4 py-3 font-semibold">Agenda</th><th className="px-4 py-3 font-semibold">Task</th><th className="px-4 py-3 font-semibold">Owner</th><th className="px-4 py-3 font-semibold">Deadline</th><th className="px-4 py-3 font-semibold">Status</th></tr></thead> 
            <tbody className="divide-y divide-slate-200"> 
              {rows.length === 0 ? ( 
                <tr><td colSpan={5} className="px-4 py-6 text-center text-slate-600">{emptyMessage}</td></tr> 
              ) : ( 
                rows.map((task) => ( 
                  <tr key={task.id}><td className="px-4 py-4 font-medium text-slate-900">{task.agenda_no ?? "-"}</td><td className="px-4 py-4 text-slate-800">{task.task_description}</td><td className="px-4 py-4 text-slate-600">{task.assigned_to ?? "-"}</td><td className="px-4 py-4 text-slate-600">{task.deadline ?? "-"}</td><td className="px-4 py-4">{enableStatusEdit ? <select value={task.status} disabled={savingId === task.id} onChange={(event) => void handleStatusChange(task, event.target.value)} className="rounded-lg border border-slate-300 px-3 py-2 text-sm text-slate-700 disabled:bg-slate-100">{statusOptions.map((option) => <option key={option} value={option}>{option}</option>)}</select> : <StatusBadge status={task.status} />}</td></tr> 
                )) 
              )} 
            </tbody></table> 
        </div> 
      </div> 
    </div> 
  ); 
}
