import { useState, useEffect } from 'react'
import { Auth } from './components/Auth'
import { QueryInput } from './components/QueryInput'
import { QueryResult } from './components/QueryResult'
import { QueryHistory } from './components/QueryHistory'
import { AuthResponse, User } from './types'

function App() {
  const [user, setUser] = useState<User | null>(null)
  const [selectedQueryId, setSelectedQueryId] = useState<number | null>(null)
  const [showQueryResult, setShowQueryResult] = useState(false)

  useEffect(() => {
    const token = localStorage.getItem('token')
    if (!token) {
      setUser(null)
    }
  }, [])

  const handleAuthSuccess = (response: AuthResponse) => {
    localStorage.setItem('token', response.access_token)
    setUser(response.user)
  }

  const handleLogout = () => {
    localStorage.removeItem('token')
    setUser(null)
    setSelectedQueryId(null)
    setShowQueryResult(false)
  }

  const handleQuerySelect = (queryId: number | null) => {
    setSelectedQueryId(queryId)
    setShowQueryResult(!!queryId)
  }

  const handleQueryDelete = () => {
    setSelectedQueryId(null)
    setShowQueryResult(false)
  }

  if (!user) {
    return <Auth onAuthSuccess={handleAuthSuccess} />
  }

  return (
    <div className="min-h-screen bg-gray-100">
      <nav className="bg-white shadow-sm">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <div className="flex justify-between h-16">
            <div className="flex items-center">
              <h1 className="text-xl font-semibold text-gray-900">
                Text to SQL Assistant
              </h1>
            </div>
            <div className="flex items-center">
              <span className="text-gray-700 mr-4">Welcome, {user.username}!</span>
              <button
                onClick={handleLogout}
                className="inline-flex items-center px-4 py-2 border border-transparent text-sm font-medium rounded-md text-white bg-indigo-600 hover:bg-indigo-700 focus:outline-none focus:ring-2 focus:ring-offset-2 focus:ring-indigo-500"
              >
                Logout
              </button>
            </div>
          </div>
        </div>
      </nav>

      <main className="max-w-7xl mx-auto py-6 sm:px-6 lg:px-8">
        <div className="px-4 py-6 sm:px-0">
          <div className="grid grid-cols-4 gap-4">
            <div className="col-span-1">
              <QueryHistory 
                onSelectQuery={handleQuerySelect} 
                selectedQuery={selectedQueryId}
                onDeleteQuery={handleQueryDelete}
              />
            </div>
            <div className="col-span-3">
              <div className="space-y-4">
                <QueryInput />
                {showQueryResult && selectedQueryId && (
                  <div className="bg-white shadow rounded-lg p-4">
                    <h2 className="text-lg font-medium text-gray-900 mb-4">Query Result</h2>
                    <QueryResult queryId={selectedQueryId} />
                  </div>
                )}
              </div>
            </div>
          </div>
        </div>
      </main>
    </div>
  )
}

export default App
