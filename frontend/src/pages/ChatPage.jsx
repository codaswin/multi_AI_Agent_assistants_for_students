// frontend/src/pages/ChatPage.jsx
import React, { useState, useRef, useEffect } from 'react';
import { Send, User, Bot, Loader2, Link as LinkIcon, CheckCircle2 } from 'lucide-react';
import api from '../services/api';

const ChatPage = () => {
  const [messages, setMessages] = useState([
    { role: 'ai', text: 'Hello! I am your CAT Mentorship AI Assistant. How can I help you today?' }
  ]);
  const [input, setInput] = useState('');
  const [isLoading, setIsLoading] = useState(false);
  const messagesEndRef = useRef(null);

  // Auto-scroll to bottom when new messages arrive
  const scrollToBottom = () => {
    messagesEndRef.current?.scrollIntoView({ behavior: 'smooth' });
  };
  useEffect(() => { scrollToBottom(); }, [messages]);

  const handleSend = async (e) => {
    e.preventDefault();
    if (!input.trim() || isLoading) return;

    const userQuery = input.trim();
    setInput('');
    setMessages(prev => [...prev, { role: 'user', text: userQuery }]);
    setIsLoading(true);

    try {
      // Call our FastAPI backend
      const response = await api.post('/chat/', { query: userQuery });
      const { data } = response;
      
      setMessages(prev => [...prev, { 
        role: 'ai', 
        text: data.answer,
        source: data.source,
        confidence: data.confidence,
        urls: data.sources,
        isVerified: data.is_verified
      }]);
    } catch (error) {
      setMessages(prev => [...prev, { 
        role: 'ai', 
        text: "I'm sorry, I encountered an internal error while connecting to my agent network. Please try again.",
        isError: true 
      }]);
    } finally {
      setIsLoading(false);
    }
  };

  return (
    <div className="flex flex-col h-full max-w-5xl mx-auto bg-white rounded-2xl shadow-sm border border-slate-200 overflow-hidden">
      
      {/* Chat History Area */}
      <div className="flex-1 overflow-y-auto p-6 space-y-6">
        {messages.map((msg, idx) => (
          <div key={idx} className={`flex gap-4 ${msg.role === 'user' ? 'flex-row-reverse' : 'flex-row'}`}>
            
            {/* Avatar */}
            <div className={`flex-shrink-0 w-10 h-10 rounded-full flex items-center justify-center ${
              msg.role === 'user' ? 'bg-primary-600 text-white' : 'bg-slate-100 text-slate-600 border border-slate-200'
            }`}>
              {msg.role === 'user' ? <User size={20} /> : <Bot size={20} />}
            </div>

            {/* Message Bubble */}
            <div className={`flex flex-col max-w-[80%] ${msg.role === 'user' ? 'items-end' : 'items-start'}`}>
              <div className={`px-5 py-3.5 rounded-2xl ${
                msg.role === 'user' 
                  ? 'bg-primary-600 text-white rounded-tr-sm' 
                  : msg.isError 
                    ? 'bg-red-50 text-red-700 border border-red-200 rounded-tl-sm'
                    : 'bg-slate-50 text-slate-800 border border-slate-200 rounded-tl-sm shadow-sm'
              }`}>
                <p className="whitespace-pre-wrap leading-relaxed">{msg.text}</p>
                
                {/* AI Meta Data (Sources & Confidence) */}
                {msg.role === 'ai' && !msg.isError && msg.source && (
                  <div className="mt-4 pt-3 border-t border-slate-200/60 flex flex-wrap gap-x-4 gap-y-2 text-xs text-slate-500">
                    <span className="flex items-center gap-1 font-medium text-slate-600">
                      <DatabaseIcon source={msg.source} />
                      {msg.source === 'internal_knowledge' ? 'Internal RAG' : 'Web Research'}
                    </span>
                    
                    {msg.confidence !== null && (
                      <span>Confidence: <span className="font-semibold">{(msg.confidence * 100).toFixed(1)}%</span></span>
                    )}
                    
                    {msg.isVerified && (
                      <span className="flex items-center gap-1 text-green-600 bg-green-50 px-2 py-0.5 rounded-full border border-green-200">
                        <CheckCircle2 size={12} /> Logged to Docs
                      </span>
                    )}
                  </div>
                )}

                {/* URL Citations */}
                {msg.urls && msg.urls.length > 0 && (
                  <div className="mt-3 space-y-1">
                    <p className="text-xs font-semibold text-slate-500 uppercase tracking-wider">Sources:</p>
                    {msg.urls.map((url, i) => (
                      <a key={i} href={url} target="_blank" rel="noopener noreferrer" className="flex items-center gap-1 text-xs text-primary-600 hover:underline truncate max-w-xs">
                        <LinkIcon size={12} /> {url}
                      </a>
                    ))}
                  </div>
                )}
              </div>
            </div>
          </div>
        ))}
        
        {/* Loading Indicator */}
        {isLoading && (
          <div className="flex gap-4 flex-row">
            <div className="flex-shrink-0 w-10 h-10 rounded-full bg-slate-100 flex items-center justify-center border border-slate-200">
              <Bot size={20} className="text-slate-500" />
            </div>
            <div className="px-5 py-4 bg-slate-50 border border-slate-200 rounded-2xl rounded-tl-sm flex items-center gap-3">
              <Loader2 size={18} className="text-primary-500 animate-spin" />
              <span className="text-sm text-slate-500 animate-pulse">Agents are researching...</span>
            </div>
          </div>
        )}
        <div ref={messagesEndRef} />
      </div>

      {/* Input Area */}
      <div className="p-4 bg-slate-50 border-t border-slate-200">
        <form onSubmit={handleSend} className="relative flex items-center">
          <input
            type="text"
            value={input}
            onChange={(e) => setInput(e.target.value)}
            disabled={isLoading}
            placeholder="Ask a question about the mentorship program..."
            className="w-full pl-6 pr-14 py-4 bg-white border border-slate-300 rounded-xl focus:outline-none focus:ring-2 focus:ring-primary-500 focus:border-transparent transition-all shadow-sm disabled:bg-slate-50 disabled:text-slate-400"
          />
          <button
            type="submit"
            disabled={!input.trim() || isLoading}
            className="absolute right-2 p-2.5 bg-primary-600 text-white rounded-lg hover:bg-primary-700 disabled:bg-slate-300 disabled:cursor-not-allowed transition-colors"
          >
            <Send size={18} />
          </button>
        </form>
      </div>
    </div>
  );
};

// Simple helper icon component
const DatabaseIcon = ({ source }) => {
  return source === 'internal_knowledge' ? (
    <svg className="w-3.5 h-3.5" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path strokeLinecap="round" strokeLinejoin="round" strokeWidth="2" d="M4 7v10c0 2.21 3.582 4 8 4s8-1.79 8-4V7M4 7c0 2.21 3.582 4 8 4s8-1.79 8-4M4 7c0-2.21 3.582-4 8-4s8 1.79 8 4m0 5c0 2.21-3.582 4-8 4s-8-1.79-8-4"></path></svg>
  ) : (
    <svg className="w-3.5 h-3.5" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path strokeLinecap="round" strokeLinejoin="round" strokeWidth="2" d="M21 12a9 9 0 01-9 9m9-9a9 9 0 00-9-9m9 9H3m9 9a9 9 0 01-9-9m9 9c1.657 0 3-4.03 3-9s-1.343-9-3-9m0 18c-1.657 0-3-4.03-3-9s1.343-9 3-9m-9 9a9 9 0 019-9"></path></svg>
  );
};

export default ChatPage;