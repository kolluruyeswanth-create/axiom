// The page shell standardizes page headers so feature pages stay visually consistent.
type PageShellProps = { 
  title: string; 
  description: string; 
  children: React.ReactNode; 
}; 
 
export function PageShell({ title, description, children }: PageShellProps) { 
  return ( 
    <main className="space-y-6"> 
      <section className="rounded-2xl border border-slate-200 bg-white px-6 py-5"> 
        <h2 className="text-2xl font-semibold text-slate-900">{title}</h2> 
        <p className="mt-2 text-sm text-slate-600">{description}</p> 
      </section> 
      {children} 
    </main> 
  ); 
}
