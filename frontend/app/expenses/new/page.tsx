'use client'
import { useState } from 'react'
import axios from 'axios'

const API = process.env.NEXT_PUBLIC_API_BASE_URL || 'http://172.21.125.142:8000'

export default function NewExpense() {
  const [token, setToken] = useState('')
  const [accountId, setAccountId] = useState('')
  const [amount, setAmount] = useState('')
  const [dueDate, setDueDate] = useState('')
  const [result, setResult] = useState<any>(null)

  const demoRegister = async () => {
    const r = await axios.post(`${API}/api/v1/auth/register`, {
      email: `demo+${Date.now()}@example.com`, password: 'demo123', full_name: 'Demo'
    })
    setToken(r.data.access_token)
  }

  const createAccount = async () => {
    const r = await axios.post(`${API}/api/v1/accounts/`, {
      name: 'Carteira', type: 'cash', currency: 'BRL', is_default: true
    }, { headers: { Authorization: `Bearer ${token}` }})
    setAccountId(r.data.id)
  }


  const submit = async (e: React.FormEvent) => {
    e.preventDefault()
    const r = await axios.post(`${API}/api/v1/expenses/quick`, {
      account_id: accountId,
      amount: parseFloat(amount),
      due_date: dueDate
    }, { headers: { Authorization: `Bearer ${token}` }})
    setResult(r.data)
  }


  return (
    <div className="space-y-6">
      <h2 className="text-xl font-semibold">Cadastro Rápido de Despesa</h2>


      <div className="flex gap-2">
        <button onClick={demoRegister} className="px-3 py-2 bg-black text-white rounded">1) Criar usuário demo</button>
        <button onClick={createAccount} disabled={!token} className="px-3 py-2 bg-black/80 text-white rounded disabled:opacity-50">2) Criar conta</button>
      </div>


      <form onSubmit={submit} className="space-y-4 max-w-md">
        <input type="text" placeholder="Token (se já tiver)" value={token} onChange={e=>setToken(e.target.value)} className="w-full border p-2 rounded" />
        <input type="text" placeholder="Account ID" value={accountId} onChange={e=>setAccountId(e.target.value)} className="w-full border p-2 rounded" />
        <input type="number" step="0.01" placeholder="Valor" value={amount} onChange={e=>setAmount(e.target.value)} className="w-full border p-2 rounded" />
        <input type="date" value={dueDate} onChange={e=>setDueDate(e.target.value)} className="w-full border p-2 rounded" />
        <button type="submit" disabled={!token || !accountId} className="px-4 py-2 bg-blue-600 text-white rounded disabled:opacity-50">Salvar rápido</button>
      </form>


      {result && (
        <pre className="p-3 bg-gray-100 rounded overflow-auto">{JSON.stringify(result, null, 2)}</pre>
      )}
    </div>
  )
}
