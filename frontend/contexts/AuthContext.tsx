'use client';

import React, { createContext, useContext, useEffect, useState, ReactNode } from 'react';

interface User {
  id: string;
  email: string;
  name?: string;
}

interface AuthContextType {
  user: User | null;
  token: string | null;
  loading: boolean;
  login: (email: string, password: string) => Promise<boolean>;
  logout: () => void;
  getAuthToken: () => string | null;
  refreshAuthToken: () => Promise<boolean>;
}

const AuthContext = createContext<AuthContextType | undefined>(undefined);

interface AuthProviderProps {
  children: ReactNode;
}

export const AuthProvider: React.FC<AuthProviderProps> = ({ children }) => {
  const [user, setUser] = useState<User | null>(null);
  const [token, setToken] = useState<string | null>(null);
  const [loading, setLoading] = useState(true);

  // Initialize auth state from localStorage on mount
  useEffect(() => {
    const storedToken = localStorage.getItem('auth-token');
    const storedUser = localStorage.getItem('auth-user');

    if (storedToken && storedUser) {
      try {
        const parsedUser = JSON.parse(storedUser);
        setToken(storedToken);
        setUser(parsedUser);
      } catch (error) {
        console.error('Error parsing stored auth data:', error);
        // Clear invalid stored data
        localStorage.removeItem('auth-token');
        localStorage.removeItem('auth-user');
      }
    }

    setLoading(false);
  }, []);

  const login = async (email: string, password: string): Promise<boolean> => {
    try {
      // In a real implementation, this would call your login API
      // For now, we'll simulate a successful login
      const mockUser: User = {
        id: 'mock-user-id',
        email: email,
        name: email.split('@')[0] // Just for demo
      };

      const mockToken = `mock-jwt-token-for-${email}`;

      // Store in localStorage
      localStorage.setItem('auth-token', mockToken);
      localStorage.setItem('auth-user', JSON.stringify(mockUser));

      setUser(mockUser);
      setToken(mockToken);

      return true;
    } catch (error) {
      console.error('Login error:', error);
      return false;
    }
  };

  const logout = () => {
    // Clear from localStorage
    localStorage.removeItem('auth-token');
    localStorage.removeItem('auth-user');

    setUser(null);
    setToken(null);
  };

  const getAuthToken = (): string | null => {
    return localStorage.getItem('auth-token');
  };

  const refreshAuthToken = async (): Promise<boolean> => {
    // In a real implementation, this would call your token refresh API
    // For now, we'll just return true if a token exists
    const currentToken = getAuthToken();
    if (currentToken) {
      // Simulate token refresh
      return true;
    }
    return false;
  };

  const contextValue: AuthContextType = {
    user,
    token,
    loading,
    login,
    logout,
    getAuthToken,
    refreshAuthToken,
  };

  return (
    <AuthContext.Provider value={contextValue}>
      {children}
    </AuthContext.Provider>
  );
};

export const useAuth = (): AuthContextType => {
  const context = useContext(AuthContext);
  if (context === undefined) {
    throw new Error('useAuth must be used within an AuthProvider');
  }
  return context;
};