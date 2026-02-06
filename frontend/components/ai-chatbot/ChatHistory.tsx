'use client';

import React, { useState, useEffect } from 'react';
import { format } from 'date-fns';
import aiAgentClient, { ConversationSummary } from '@/lib/api/ai-agent';

interface ChatHistoryProps {
  onSelectConversation: (conversationId: string) => void;
  selectedConversationId?: string;
  className?: string;
}

const ChatHistory: React.FC<ChatHistoryProps> = ({
  onSelectConversation,
  selectedConversationId,
  className = ''
}) => {
  const [conversations, setConversations] = useState<ConversationSummary[]>([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    loadConversations();
  }, []);

  const loadConversations = async () => {
    try {
      setLoading(true);
      const response = await aiAgentClient.getConversations();
      setConversations(response.conversations);
      setError(null);
    } catch (err) {
      console.error('Error loading conversations:', err);
      setError('Failed to load conversation history');
    } finally {
      setLoading(false);
    }
  };

  const handleDeleteConversation = async (conversationId: string, e: React.MouseEvent) => {
    e.stopPropagation(); // Prevent selecting the conversation when deleting

    if (window.confirm('Are you sure you want to delete this conversation?')) {
      try {
        await aiAgentClient.deleteConversation(conversationId);

        // Remove from local state
        setConversations(prev => prev.filter(conv => conv.id !== conversationId));

        // If this was the selected conversation, clear the selection
        if (selectedConversationId === conversationId) {
          onSelectConversation(''); // Pass empty string to clear selection
        }
      } catch (err) {
        console.error('Error deleting conversation:', err);
        alert('Failed to delete conversation');
      }
    }
  };

  if (loading) {
    return (
      <div className={`bg-white rounded-lg shadow-md p-4 ${className}`}>
        <h3 className="font-semibold text-gray-800 mb-3">Recent Conversations</h3>
        <div className="space-y-2">
          {[1, 2, 3].map((i) => (
            <div key={i} className="animate-pulse flex items-center justify-between p-2 bg-gray-100 rounded">
              <div className="h-4 bg-gray-300 rounded w-3/4"></div>
            </div>
          ))}
        </div>
      </div>
    );
  }

  if (error) {
    return (
      <div className={`bg-white rounded-lg shadow-md p-4 ${className}`}>
        <h3 className="font-semibold text-gray-800 mb-3">Recent Conversations</h3>
        <div className="text-red-500 text-sm">{error}</div>
        <button
          onClick={loadConversations}
          className="mt-2 text-blue-500 hover:text-blue-700 text-sm underline"
        >
          Retry
        </button>
      </div>
    );
  }

  return (
    <div className={`bg-white rounded-lg shadow-md p-4 ${className}`} role="region" aria-label="Conversation history">
      <h3 className="font-semibold text-gray-800 mb-3">Recent Conversations</h3>
      {conversations.length === 0 ? (
        <p className="text-gray-500 text-sm italic">No recent conversations</p>
      ) : (
        <div className="space-y-2 max-h-64 overflow-y-auto">
          {conversations.map((conversation) => (
            <div
              key={conversation.id}
              onClick={() => onSelectConversation(conversation.id)}
              className={`p-2 rounded cursor-pointer transition-colors ${
                selectedConversationId === conversation.id
                  ? 'bg-blue-100 border-l-4 border-blue-500'
                  : 'hover:bg-gray-100'
              }`}
              role="button"
              tabIndex={0}
              onKeyDown={(e) => {
                if (e.key === 'Enter' || e.key === ' ') {
                  onSelectConversation(conversation.id);
                }
              }}
              aria-label={`Conversation from ${format(new Date(conversation.created_at), 'MMM d, yyyy')} - ${conversation.last_message_preview}`}
            >
              <div className="flex justify-between items-start">
                <div className="flex-1 min-w-0">
                  <p className="text-sm font-medium text-gray-900 truncate">
                    {format(new Date(conversation.updated_at), 'MMM d, yyyy')}
                  </p>
                  <p className="text-xs text-gray-500 truncate">
                    {conversation.last_message_preview}
                  </p>
                </div>
                <button
                  onClick={(e) => handleDeleteConversation(conversation.id, e)}
                  className="ml-2 text-gray-400 hover:text-red-500 focus:outline-none focus:ring-2 focus:ring-red-500 rounded p-1"
                  aria-label={`Delete conversation ${conversation.id}`}
                >
                  <svg xmlns="http://www.w3.org/2000/svg" className="h-4 w-4" viewBox="0 0 20 20" fill="currentColor">
                    <path
                      fillRule="evenodd"
                      d="M9 2a1 1 0 00-.894.553L7.382 4H4a1 1 0 000 2v10a2 2 0 002 2h8a2 2 0 002-2V6a1 1 0 100-2h-3.382l-.724-1.447A1 1 0 0011 2H9zM7 8a1 1 0 012 0v6a1 1 0 11-2 0V8zm5-1a1 1 0 00-1 1v6a1 1 0 102 0V8a1 1 0 00-1-1z"
                      clipRule="evenodd"
                    />
                  </svg>
                </button>
              </div>
            </div>
          ))}
        </div>
      )}
      <button
        onClick={loadConversations}
        className="mt-3 text-blue-500 hover:text-blue-700 text-sm underline"
        aria-label="Refresh conversation list"
      >
        Refresh
      </button>
    </div>
  );
};

export default ChatHistory;