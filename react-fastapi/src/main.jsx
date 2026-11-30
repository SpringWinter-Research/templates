import React, {useEffect, useState} from 'react';
import {createRoot} from 'react-dom/client';
import {apiUrl} from './config.mjs';
function App() {
  const [message, setMessage] = useState('Loading…');
  useEffect(() => {const controller = new AbortController();
    fetch(apiUrl(import.meta.env.VITE_API_URL || window.location.origin), {signal: controller.signal})
      .then(response => {if (!response.ok) throw Error('request failed'); return response.json();})
      .then(data => setMessage(data.message)).catch(error => {if (error.name !== 'AbortError') setMessage('Backend unavailable. Check VITE_API_URL and CORS_ORIGINS.');});
    return () => controller.abort();
  }, []);
  return <main><h1>React + FastAPI</h1><p role="status">{message}</p></main>;
}
createRoot(document.getElementById('root')).render(<App/>);
