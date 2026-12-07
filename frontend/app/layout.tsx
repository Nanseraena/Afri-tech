import './globals.css';
import type { Metadata } from 'next';
export const metadata:Metadata={title:'AfriTech Opportunity Tracker',description:'Track your next technology opportunity.'};
export default function RootLayout({children}:{children:React.ReactNode}){return <html lang="en"><body>{children}</body></html>}
