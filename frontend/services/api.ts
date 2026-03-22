// API helpers keep backend calls in one place so endpoints and error handling stay easy to maintain.
import { Meeting, Task, User } from "@/types"; 
 
const API_BASE_URL = process.env.NEXT_PUBLIC_API_BASE_URL ?? "http://127.0.0.1:8000"; 
 
async function request<T>(path: string): Promise<T> { 
  const response = await fetch(`${API_BASE_URL}${path}`, { cache: "no-store" }); 
  if (!response.ok) { 
    throw new Error(`Request failed with status ${response.status}`); 
  } 
  return response.json() as Promise<T>; 
} 
 
export async function updateTaskStatus(taskId: number, payload: { status: string; completed_on: string | null }) { 
  const response = await fetch(`${API_BASE_URL}/tasks/${taskId}`, { 
    method: "PUT", 
    headers: { "Content-Type": "application/json" }, 
    body: JSON.stringify(payload), 
  }); 
  if (!response.ok) { 
    const data = await response.json().catch(() => ({})); 
    throw new Error(data.detail ?? "Failed to update task."); 
  } 
  return response.json() as Promise<Task>; 
} 
 
export function getMeetings(): Promise<Meeting[]> { 
  return request<Meeting[]>("/meetings/"); 
} 
 
export function getMeeting(meetingId: number): Promise<Meeting> { 
  return request<Meeting>(`/meetings/${meetingId}`); 
} 
 
export function getTasks(): Promise<Task[]> { 
  return request<Task[]>("/tasks/"); 
} 
 
export function getUsers(): Promise<User[]> { 
  return request<User[]>("/users/"); 
}
