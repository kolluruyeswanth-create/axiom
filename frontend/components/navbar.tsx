// The navbar anchors the product identity so internal users always know which system they are using.
export function Navbar() { 
  return ( 
    <header className="border-b border-slate-200 bg-white"> 
      <div className="mx-auto flex max-w-7xl items-center justify-between px-4 py-4 md:px-6"> 
        <div> 
          <p className="text-xs font-semibold uppercase tracking-[0.2em] text-slate-500">Internal System</p> 
          <h1 className="mt-1 text-xl font-semibold text-slate-800">Axiom MOM Task Tracker</h1> 
        </div> 
        <div className="rounded-full bg-slate-100 px-4 py-2 text-sm text-slate-600">Business Dashboard</div> 
      </div> 
    </header> 
  ); 
} 
