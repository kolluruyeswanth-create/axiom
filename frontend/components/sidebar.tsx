// The sidebar centralizes navigation links so new sections can be added in one place.
import Link from "next/link"; 
 
const links = [ 
  { href: "/", label: "Dashboard" }, 
  { href: "/meetings", label: "Meetings" }, 
  { href: "/tasks", label: "Tasks" }, 
  { href: "/users", label: "Users" }, 
]; 
 
export function Sidebar() { 
  return ( 
    <aside className="hidden w-56 shrink-0 rounded-2xl border border-slate-200 bg-white p-4 md:block"> 
      <nav className="space-y-2"> 
        {links.map((link) => ( 
          <Link key={link.href} href={link.href} className="block rounded-xl px-4 py-3 text-sm font-medium text-slate-600 hover:bg-slate-100 hover:text-slate-900"> 
            {link.label} 
          </Link> 
        ))} 
      </nav> 
    </aside> 
  ); 
} 
