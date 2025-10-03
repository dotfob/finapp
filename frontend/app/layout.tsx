import './globals.css'
import type { Metadata } from 'next'


export const metadata: Metadata = {
  title: 'FinApp',
  description: 'Gestão financeira pessoal',
  manifest: '/manifest.json'
}


export default function RootLayout({ children }: { children: React.ReactNode }) {
  return (
    <html lang="pt-br">
      <body className="min-h-screen bg-gray-50 text-gray-900">
        <header className="p-4 shadow bg-white sticky top-0 z-10">
          <div className="max-w-5xl mx-auto flex items-center justify-between">
            <h1 className="font-semibold">FinApp</h1>
          </div>
        </header>
        <main className="max-w-5xl mx-auto p-4">{children}</main>
       </body>
     </html>
  )
}
