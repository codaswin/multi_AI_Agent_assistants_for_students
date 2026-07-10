// frontend/src/layouts/MainLayout.jsx
import React from 'react';
import { Outlet, NavLink } from 'react-router-dom';
import { MessageSquare, Database, Settings, Activity } from 'lucide-react';

const MainLayout = () => {
  const navItems = [
    { name: 'Mentorship AI', path: '/', icon: <MessageSquare size={20} /> },
    { name: 'Knowledge Base', path: '/kb', icon: <Database size={20} /> },
    { name: 'System Status', path: '/status', icon: <Activity size={20} /> },
    { name: 'Settings', path: '/settings', icon: <Settings size={20} /> },
  ];

  return (
    <div className="flex h-screen w-full bg-slate-50 overflow-hidden">
      
      {/* Sidebar */}
      <aside className="w-64 bg-sidebar text-slate-300 flex flex-col shadow-xl z-10">
        <div className="h-16 flex items-center px-6 border-b border-slate-700 bg-slate-900">
          <span className="text-xl font-bold text-white tracking-wide">CAT AI<span className="text-primary-500">.</span></span>
        </div>
        
        <nav className="flex-1 py-6 px-3 space-y-1">
          {navItems.map((item) => (
            <NavLink
              key={item.name}
              to={item.path}
              className={({ isActive }) =>
                `flex items-center gap-3 px-3 py-2.5 rounded-lg transition-colors duration-200 ${
                  isActive 
                    ? 'bg-primary-600 text-white font-medium' 
                    : 'hover:bg-slate-800 hover:text-white'
                }`
              }
            >
              {item.icon}
              {item.name}
            </NavLink>
          ))}
        </nav>
        
        <div className="p-4 border-t border-slate-700 text-xs text-slate-500">
          v1.0.0-enterprise
        </div>
      </aside>

      {/* Main Content Wrapper */}
      <div className="flex flex-col flex-1 overflow-hidden">
        {/* Top Header */}
        <header className="h-16 bg-white border-b border-slate-200 flex items-center justify-between px-8 z-0 shadow-sm">
          <h2 className="text-lg font-semibold text-slate-700">Workspace</h2>
          <div className="flex items-center gap-4">
            <div className="h-8 w-8 rounded-full bg-primary-100 flex items-center justify-center text-primary-600 font-bold border border-primary-200">
              A
            </div>
          </div>
        </header>

        {/* Dynamic Page Content goes inside Outlet */}
        <main className="flex-1 overflow-auto p-8 bg-slate-50">
          <Outlet />
        </main>
      </div>
      
    </div>
  );
};

export default MainLayout;