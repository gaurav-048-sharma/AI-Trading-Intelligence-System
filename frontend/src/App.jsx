import { useEffect, useState } from "react"

function App() {
  const [data, setData] = useState(null)
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState(null)

  const fetchData = async () => {
    try {
      const res = await fetch("http://127.0.0.1:8000/signal-real/AAPL")

      if (!res.ok) {
        throw new Error("API error")
      }

      const json = await res.json()

      // handle backend error
      if (json.error) {
        setError(json.error)
        return
      }

      setData(json)
      setLoading(false)
    } catch (err) {
      console.error(err)
      setError("Failed to fetch data")
    }
  }

  useEffect(() => {
    fetchData()

    const interval = setInterval(fetchData, 5000)

    return () => clearInterval(interval)
  }, [])

  // 🔥 LOADING STATE
  if (loading) {
    return (
      <div className="bg-black min-h-screen text-white flex items-center justify-center">
        <h1 className="text-xl">Loading...</h1>
      </div>
    )
  }

  // 🔥 ERROR STATE
  if (error) {
    return (
      <div className="bg-black min-h-screen text-red-500 flex items-center justify-center">
        <h1>{error}</h1>
      </div>
    )
  }

  // 🔥 SAFETY CHECK
  if (!data) {
    return null
  }

  return (
    <div className="bg-black min-h-screen text-white p-10">
      <h1 className="text-3xl font-bold mb-6">AI Trading Dashboard</h1>

      <h2 className="text-xl mb-4">AAPL</h2>

      <div className="space-y-3">
        <p>💰 Current: {data.current_price?.toFixed(2)}</p>
        <p>🤖 Prediction: {data.prediction?.toFixed(2)}</p>

        <p
          className={
            data.signal === "BUY"
              ? "text-green-400 text-2xl font-bold"
              : "text-red-400 text-2xl font-bold"
          }
        >
          {data.signal}
        </p>

        <p className="text-gray-400 text-sm">
          Last updated: {data.time || "N/A"}
        </p>
      </div>
    </div>
  )
}

export default App