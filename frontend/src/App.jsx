// frontend/src/App.jsx
import React from 'react';
import { BrowserRouter, Routes, Route } from 'react-router-dom';
import MainLayout from './layouts/MainLayout';
import ChatPage from './pages/ChatPage';

// Temporary placeholder page for Knowledge Base Stats
const KBPage = () => <div className="text-slate-600">Knowledge Base Stats (Coming in Phase 11)</div>;

function App() {
  return (
    <BrowserRouter>
      <Routes>
        <Route path="/" element={<MainLayout />}>
          <Route index element={<ChatPage />} />
          <Route path="kb" element={<KBPage />} />
          <Route path="status" element={<div className="text-slate-600 p-6 bg-white rounded-xl shadow-sm border border-slate-200">System is Healthy and connected to the CrewAI Backend.</div>} />
          <Route path="settings" element={<div className="text-slate-600">Settings Configuration.</div>} />
        </Route>
      </Routes>
    </BrowserRouter>
  );
}

export default App;