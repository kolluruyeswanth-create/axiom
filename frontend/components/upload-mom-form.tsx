// This form is isolated so MOM upload behavior can evolve without touching the meetings page layout.
"use client"; 
 
import { useRouter } from "next/navigation"; 
import { useState } from "react"; 
 
const API_BASE_URL = process.env.NEXT_PUBLIC_API_BASE_URL ?? "http://127.0.0.1:8000"; 
 
export function UploadMomForm() { 
  const router = useRouter(); 
  const [file, setFile] = useState<File | null>(null); 
  const [loading, setLoading] = useState(false); 
  const [message, setMessage] = useState<string | null>(null); 
  const [error, setError] = useState<string | null>(null); 
 
  async function handleSubmit(event: React.FormEvent<HTMLFormElement>) { 
    event.preventDefault(); 
    if (!file) { 
      setError("Please select a .docx MOM file."); 
      return; 
    } 
    setLoading(true); 
    setError(null); 
    setMessage(null); 
    try { 
      const formData = new FormData(); 
      formData.append("file", file); 
      const response = await fetch(`${API_BASE_URL}/upload-mom`, { method: "POST", body: formData }); 
      const payload = await response.json(); 
      if (!response.ok) { 
        throw new Error(payload.detail ?? "Upload failed."); 
      } 
      setMessage(`Meeting ${payload.meeting_id} created with ${payload.tasks_created} tasks.`); 
      setFile(null); 
      router.refresh(); 
    } catch (uploadError) { 
      setError(uploadError instanceof Error ? uploadError.message : "Upload failed."); 
    } finally { 
      setLoading(false); 
    } 
  } 
 
  return ( 
    <form onSubmit={handleSubmit} className="rounded-2xl border border-slate-200 bg-white p-5 shadow-sm"> 
      <div className="flex flex-col gap-4 md:flex-row md:items-end"> 
        <div className="flex-1"> 
          <label className="mb-2 block text-sm font-medium text-slate-700">Upload MOM Document</label> 
          <input type="file" accept=".docx" onChange={(event) => setFile(event.target.files?.[0] ?? null)} className="block w-full rounded-xl border border-slate-300 px-3 py-2 text-sm text-slate-700" /> 
        </div> 
        <button type="submit" disabled={loading} className="rounded-xl bg-slate-900 px-5 py-2.5 text-sm font-semibold text-white disabled:cursor-not-allowed disabled:bg-slate-400"> 
          {loading ? "Uploading..." : "Upload MOM"} 
        </button> 
      </div> 
      {message ? <p className="mt-3 text-sm text-green-700">{message}</p> : null} 
      {error ? <p className="mt-3 text-sm text-red-700">{error}</p> : null} 
    </form> 
  ); 
} 
