// The users page exposes task owners and is reserved for future admin expansion.
import { PageShell } from "@/components/page-shell"; 
import { getUsers } from "@/services/api"; 
import { User } from "@/types"; 
 
export default async function UsersPage() { 
  let users: User[] = []; 
  let error: string | undefined; 
  try { 
    users = await getUsers(); 
  } catch { 
    error = "Unable to load users. Confirm the backend is running."; 
  } 
  return ( 
    <PageShell title="Users" description="Directory of users available for assignments and follow-up."> 
      {error ? <div className="rounded-2xl border border-red-200 bg-red-50 p-4 text-sm text-red-700">{error}</div> : null} 
      <div className="overflow-hidden rounded-2xl border border-slate-200 bg-white"> 
        <div className="overflow-x-auto"> 
          <table className="min-w-full divide-y divide-slate-200 text-sm"> 
            <thead className="bg-slate-50 text-left text-slate-600"> 
              <tr><th className="px-4 py-3 font-semibold">Name</th><th className="px-4 py-3 font-semibold">Email</th><th className="px-4 py-3 font-semibold">Department ID</th><th className="px-4 py-3 font-semibold">Role</th></tr> 
            </thead> 
            <tbody className="divide-y divide-slate-200"> 
              {users.length === 0 ? ( 
                <tr><td colSpan={4} className="px-4 py-6 text-center text-slate-600">No users available.</td></tr> 
              ) : ( 
                users.map((user) => ( 
                  <tr key={user.id}><td className="px-4 py-4 font-medium text-slate-900">{user.name}</td><td className="px-4 py-4 text-slate-600">{user.email}</td><td className="px-4 py-4 text-slate-600">{user.department_id ?? "-"}</td><td className="px-4 py-4 text-slate-600">{user.role}</td></tr> 
                )) 
              )} 
            </tbody> 
          </table> 
        </div> 
      </div> 
    </PageShell> 
  ); 
} 
