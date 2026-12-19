import { StrictMode } from 'react'
import { createRoot } from 'react-dom/client'
import './index.css'
import App from './App.tsx'
import Sidebar from './components/sidebar/Sidebar.tsx'
import Navbar from './components/navbar/Navbar.tsx'

createRoot(document.getElementById('root')!).render(
  <StrictMode>
    <div className='wrapper'>    
      <Navbar />
      <Sidebar />
      <App />
    </div>

  </StrictMode>,
)
