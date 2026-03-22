// The root layout keeps shared navigation in one place so every page looks and behaves consistently.
import type { Metadata } from "next"; 
import { Navbar } from "@/components/navbar"; 
import { Sidebar } from "@/components/sidebar"; 
import "./globals.css"; 
 
export const metadata: Metadata = { 
  title: "Axiom MOM Task Tracker", 
  description: "Track actions extracted from Minutes of Meeting documents.", 
}; 
 
export default function RootLayout({ children }: { children: React.ReactNode }) { 
  return ( 
    <html lang="en"> 
      <body> 
        <div className="min-h-screen"> 
          <Navbar /> 
          <div className="mx-auto flex max-w-7xl gap-6 px-4 py-6 md:px-6"> 
            <Sidebar /> 
            <div className="min-w-0 flex-1">{children}</div> 
          </div> 
        </div> 
      </body> 
    </html> 
  ); 
} 
