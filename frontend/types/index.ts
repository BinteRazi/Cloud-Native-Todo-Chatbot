// Core Task Entity
export interface Task {
  id: string;
  title: string;
  description: string | null;
  completed: boolean;
  createdAt: Date;
  updatedAt: Date;
  userId: string;
}

// Task Form Data
export interface TaskFormData {
  title: string;
  description: string;
  isSubmitting: boolean;
  error: string | null;
}

// Task List State
export interface TaskListState {
  tasks: Task[];
  loading: boolean;
  error: string | null;
  filter: FilterState;
}

// Filter State
export interface FilterState {
  status: 'all' | 'pending' | 'completed';
  searchQuery: string | null;
}

// Theme State
export interface ThemeState {
  mode: 'light' | 'dark' | 'system';
  isDark: boolean;
}

// API Response Types
export interface ApiResponse<T> {
  success: boolean;
  data?: T;
  error?: string;
  code?: string;
}

// Task Request DTO
export interface TaskRequest {
  title: string;
  description: string | null;
  completed: boolean;
}

// Task Response DTO
export interface TaskResponse {
  id: string;
  title: string;
  description: string | null;
  completed: boolean;
  createdAt: string; // ISO date string
  updatedAt: string; // ISO date string
  userId: string;
}

// User Info (for auth context)
export interface UserInfo {
  id: string;
  email: string;
  name: string;
  createdAt: Date;
}