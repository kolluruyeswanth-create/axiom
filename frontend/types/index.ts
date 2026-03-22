// Shared frontend types mirror backend responses so UI pages can use one consistent data shape.
export type Task = { 
  id: number; 
  meeting_id: number; 
  agenda_no: string | null; 
  task_description: string; 
  assigned_to: string | null; 
  deadline: string | null; 
  follow_up_by: string | null; 
  completed_on: string | null; 
  status: string; 
  created_at: string; 
  updated_at: string | null; 
}; 
 
export type Meeting = { 
  id: number; 
  title: string; 
  venue: string | null; 
  meeting_date: string; 
  reference_no: string | null; 
  mom_file_url: string | null; 
  created_at: string; 
  tasks: Task[]; 
}; 
 
export type User = { 
  id: number; 
  name: string; 
  email: string; 
  department_id: number | null; 
  role: string; 
  created_at: string; 
}; 
