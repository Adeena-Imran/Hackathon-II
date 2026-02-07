'use client';

import { useState, useEffect, useRef } from 'react';
import { authClient } from '@/lib/auth';
import { AuthClient } from '@/services/auth_client';

const ChatPage = () => {
  const token = AuthClient.getToken();
  const user = AuthClient.getUser();
  const [inputMessage, setInputMessage] = useState('');
  const [messages, setMessages] = useState([]);
  const [isLoading, setIsLoading] = useState(false);
  const [conversations, setConversations] = useState([]);
  const [selectedConversation, setSelectedConversation] = useState(null);
  const [activeTab, setActiveTab] = useState('chat'); // 'chat' or 'history'
  const messagesEndRef = useRef(null);

  // Load conversations on component mount
  useEffect(() => {
    if (user?.id) {
      loadConversations();
    }
  }, [user]);

  // Scroll to bottom of messages
  useEffect(() => {
    scrollToBottom();
  }, [messages]);

  const scrollToBottom = () => {
    messagesEndRef.current?.scrollIntoView({ behavior: 'smooth' });
  };

  const loadConversations = async () => {
    if (!user?.id || !token) return;

    try {
      const response = await fetch(`/api/v1/conversations/${user.id}?limit=10`, {
        headers: {
          'Authorization': `Bearer ${token}`,
        },
      });

      if (response.ok) {
        const data = await response.json();
        setConversations(data.conversations || []);
      }
    } catch (error) {
      console.error('Error loading conversations:', error);
    }
  };

  const loadConversation = async (conversationId) => {
    if (!user?.id || !token || !conversationId) return;

    try {
      const response = await fetch(`/api/v1/conversations/${user.id}/${conversationId}`, {
        headers: {
          'Authorization': `Bearer ${token}`,
        },
      });

      if (response.ok) {
        const data = await response.json();
        setSelectedConversation(data);

        // Transform messages for display
        const formattedMessages = data.messages.map(msg => ({
          id: msg.id,
          role: msg.role,
          content: msg.content,
          timestamp: new Date(msg.timestamp),
          hasToolCalls: msg.has_tool_calls,
          hasToolResponses: msg.has_tool_responses
        }));

        setMessages(formattedMessages);
        setActiveTab('chat');
      }
    } catch (error) {
      console.error('Error loading conversation:', error);
    }
  };

  const sendMessage = async () => {
    if (!inputMessage.trim() || isLoading || !user?.id || !token) return;

    const userMessage = {
      id: Date.now(),
      role: 'user',
      content: inputMessage,
      timestamp: new Date(),
    };

    // Add user message to UI immediately
    setMessages(prev => [...prev, userMessage]);
    setInputMessage('');
    setIsLoading(true);

    try {
      const requestBody = {
        message: inputMessage,
        conversation_id: selectedConversation?.conversation_id || null
      };

      const response = await fetch(`/api/v1/chat/${user.id}`, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
          'Authorization': `Bearer ${token}`,
        },
        body: JSON.stringify(requestBody),
      });

      if (response.ok) {
        const data = await response.json();

        const assistantMessage = {
          id: data.message_id,
          role: 'assistant',
          content: data.response,
          timestamp: new Date(),
          toolCalls: data.tool_calls,
          toolResults: data.tool_results
        };

        setMessages(prev => [...prev, assistantMessage]);

        // Update conversation ID if new conversation was created
        if (data.conversation_id && !selectedConversation?.conversation_id) {
          // Reload conversations to include the new one
          await loadConversations();
        }
      } else {
        const errorData = await response.json();
        setMessages(prev => [...prev, {
          id: Date.now(),
          role: 'assistant',
          content: `Error: ${errorData.detail || 'Failed to get response'}`,
          timestamp: new Date(),
        }]);
      }
    } catch (error) {
      console.error('Error sending message:', error);
      setMessages(prev => [...prev, {
        id: Date.now(),
        role: 'assistant',
        content: `Error: ${error.message || 'Network error occurred'}`,
        timestamp: new Date(),
      }]);
    } finally {
      setIsLoading(false);
    }
  };

  const startNewConversation = () => {
    setSelectedConversation(null);
    setMessages([]);
    setInputMessage('');
  };

  const formatTime = (date) => {
    return date.toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' });
  };

  const handleKeyPress = (e) => {
    if (e.key === 'Enter' && !e.shiftKey) {
      e.preventDefault();
      sendMessage();
    }
  };

  if (!user) {
    return (
      <div className="flex items-center justify-center min-h-screen">
        <p>Please log in to access the chat.</p>
      </div>
    );
  }

  return (
    <div className="flex h-screen bg-gray-50">
      {/* Sidebar for conversation history */}
      <div className={`${activeTab === 'history' ? 'w-64' : 'w-0'} transition-all duration-300 overflow-hidden bg-white border-r border-gray-200 flex flex-col`}>
        <div className="p-4 border-b border-gray-200">
          <h2 className="text-lg font-semibold">Conversations</h2>
          <button
            onClick={startNewConversation}
            className="mt-2 w-full bg-blue-500 text-white px-4 py-2 rounded-md hover:bg-blue-600 transition-colors"
          >
            New Chat
          </button>
        </div>
        <div className="flex-1 overflow-y-auto">
          {conversations.length === 0 ? (
            <p className="p-4 text-gray-500 text-sm">No conversations yet</p>
          ) : (
            <ul>
              {conversations.map((conv) => (
                <li key={conv.id}>
                  <button
                    onClick={() => loadConversation(conv.id)}
                    className={`w-full text-left p-3 hover:bg-gray-100 border-b border-gray-100 ${
                      selectedConversation?.conversation_id === conv.id ? 'bg-blue-50' : ''
                    }`}
                  >
                    <div className="font-medium text-sm truncate">{conv.title}</div>
                    <div className="text-xs text-gray-500">
                      {new Date(conv.updated_at).toLocaleDateString()}
                    </div>
                  </button>
                </li>
              ))}
            </ul>
          )}
        </div>
      </div>

      {/* Main chat area */}
      <div className="flex-1 flex flex-col">
        {/* Header */}
        <div className="bg-white border-b border-gray-200 p-4 flex items-center justify-between">
          <div className="flex space-x-2">
            <button
              onClick={() => setActiveTab(activeTab === 'chat' ? 'history' : 'chat')}
              className={`px-4 py-2 rounded-md ${
                activeTab === 'chat' ? 'bg-blue-500 text-white' : 'bg-gray-200 text-gray-700'
              }`}
            >
              {activeTab === 'chat' ? 'Hide History' : 'Show History'}
            </button>
            {selectedConversation && (
              <span className="px-4 py-2 bg-gray-100 rounded-md text-sm">
                {selectedConversation.title || 'Current Chat'}
              </span>
            )}
          </div>
          <h1 className="text-xl font-bold">AI Todo Assistant</h1>
        </div>

        {/* Messages */}
        <div className="flex-1 overflow-y-auto p-4 space-y-4">
          {messages.map((message) => (
            <div
              key={message.id}
              className={`flex ${message.role === 'user' ? 'justify-end' : 'justify-start'}`}
            >
              <div
                className={`max-w-xs lg:max-w-md xl:max-w-lg px-4 py-2 rounded-lg ${
                  message.role === 'user'
                    ? 'bg-blue-500 text-white'
                    : 'bg-gray-200 text-gray-800'
                }`}
              >
                <div className="whitespace-pre-wrap break-words">{message.content}</div>
                <div className={`text-xs mt-1 ${message.role === 'user' ? 'text-blue-100' : 'text-gray-500'}`}>
                  {formatTime(message.timestamp)}
                </div>
                {message.toolCalls && message.toolCalls.length > 0 && (
                  <div className="mt-2 text-xs opacity-75">
                    <details>
                      <summary className="cursor-pointer">Tool Calls</summary>
                      <pre className="mt-1 p-2 bg-black bg-opacity-10 rounded text-xs overflow-x-auto">
                        {JSON.stringify(message.toolCalls, null, 2)}
                      </pre>
                    </details>
                  </div>
                )}
                {message.toolResults && message.toolResults.length > 0 && (
                  <div className="mt-2 text-xs opacity-75">
                    <details>
                      <summary className="cursor-pointer">Tool Results</summary>
                      <pre className="mt-1 p-2 bg-black bg-opacity-10 rounded text-xs overflow-x-auto">
                        {JSON.stringify(message.toolResults, null, 2)}
                      </pre>
                    </details>
                  </div>
                )}
              </div>
            </div>
          ))}
          {isLoading && (
            <div className="flex justify-start">
              <div className="bg-gray-200 text-gray-800 px-4 py-2 rounded-lg max-w-xs">
                <div className="animate-pulse">Thinking...</div>
              </div>
            </div>
          )}
          <div ref={messagesEndRef} />
        </div>

        {/* Input */}
        <div className="bg-white border-t border-gray-200 p-4">
          <div className="flex space-x-2">
            <textarea
              value={inputMessage}
              onChange={(e) => setInputMessage(e.target.value)}
              onKeyPress={handleKeyPress}
              placeholder="Type your message here... (e.g., 'Add a task to buy groceries')"
              className="flex-1 border border-gray-300 rounded-md p-2 resize-none"
              rows="3"
              disabled={isLoading}
            />
            <button
              onClick={sendMessage}
              disabled={isLoading || !inputMessage.trim()}
              className="bg-blue-500 text-white px-6 py-2 rounded-md hover:bg-blue-600 disabled:opacity-50 disabled:cursor-not-allowed transition-colors"
            >
              Send
            </button>
          </div>
          <p className="text-xs text-gray-500 mt-2">
            Example commands: "Add a task to buy groceries", "Show my tasks", "Complete task 1", etc.
          </p>
        </div>
      </div>
    </div>
  );
};

export default ChatPage;