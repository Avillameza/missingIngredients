// frontend/src/App.jsx
import { useState, useEffect } from 'react'
import './App.css'

function App() {
  const [data, setData] = useState({ title: 'Loading...', view_count: 0 })

  useEffect(() => {
    // Fetch live JSON data from the Django API endpoints
    fetch('http://127.0.0')
      .then(response => response.json())
      .then(data => setData(data))
      .catch(error => console.error("Error fetching data:", error))
  }, [])

  return (
    <div className="app-container">
      <h1>Welcome to {data.title}</h1>
      <p>The server status is: <strong>Active</strong></p>
      <p>Current Page View Count: {data.view_count}</p>
    </div>
  )
}

export default App
