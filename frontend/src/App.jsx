import { useState, useEffect } from 'react'
import './App.css'

function App() {
  const [data, setData] = useState([])

  useEffect(() => {
    fetch('http://127.0.0.1:8000/bitcoin')
      .then(response => response.json())
      .then(data => setData(data))
      .catch(error => console.error('Erro:', error))
  }, [])

  return (
    <div>
      <h1>💰 Bitcoin Tracker do Gustavo</h1>
      <h3>Histórico de Preços (Reais)</h3>
      
      <ul>
        {data.map((item, index) => (
          <li key={index} style={{listStyle: 'none', margin: '10px 0', padding: '10px', border: '1px solid #444', borderRadius: '5px'}}>
            {/* Formatação automática para Real Brasileiro */}
            📅 <strong>{item.date}</strong>: {item.price.toLocaleString('pt-BR', { style: 'currency', currency: 'BRL' })}
          </li>
        ))}
      </ul>
    </div>
  )
}

export default App