// The status badge keeps task state coloring consistent everywhere tasks are shown.
type StatusBadgeProps = { 
  status: string; 
}; 
 
function getClassName(status: string) { 
  const normalized = status.toLowerCase(); 
  if (normalized === "completed") return "bg-green-100 text-green-700"; 
  if (normalized === "overdue") return "bg-red-100 text-red-700"; 
  return "bg-amber-100 text-amber-700"; 
} 
 
export function StatusBadge({ status }: StatusBadgeProps) { 
  return <span className={`inline-flex rounded-full px-3 py-1 text-xs font-semibold uppercase tracking-[0.12em] ${getClassName(status)}`}>{status}</span>; 
} 
