import { useState, useEffect } from 'react';
import { Task, TaskListState, TaskRequest } from '@/types';
import {
  getTasks,
  createTask,
  updateTask,
  deleteTask,
  toggleTaskCompletion
} from '@/lib/api';

export function useTask(userId: string) {
  const [state, setState] = useState<TaskListState>({
    tasks: [],
    loading: false,
    error: null,
    filter: {
      status: 'all',
      searchQuery: null
    }
  });

  // Load tasks from API
  const loadTasks = async (status: 'all' | 'pending' | 'completed' = 'all') => {
    setState(prev => ({ ...prev, loading: true, error: null }));

    try {
      const response = await getTasks(userId, status);
      if (response.success && response.data) {
        setState(prev => ({
          ...prev,
          tasks: response.data.map(task => ({
            ...task,
            createdAt: new Date(task.createdAt),
            updatedAt: new Date(task.updatedAt)
          })),
          loading: false
        }));
      } else {
        setState(prev => ({
          ...prev,
          loading: false,
          error: response.error || 'Failed to load tasks'
        }));
      }
    } catch (error: any) {
      setState(prev => ({
        ...prev,
        loading: false,
        error: error.message || 'Unknown error occurred'
      }));
    }
  };

  // Create a new task
  const createNewTask = async (taskData: TaskRequest) => {
    setState(prev => ({ ...prev, loading: true, error: null }));

    try {
      const response = await createTask(userId, taskData);
      if (response.success && response.data) {
        setState(prev => ({
          ...prev,
          tasks: [
            {
              ...response.data,
              createdAt: new Date(response.data.createdAt),
              updatedAt: new Date(response.data.updatedAt)
            },
            ...prev.tasks
          ],
          loading: false
        }));
        return response.data;
      } else {
        setState(prev => ({
          ...prev,
          loading: false,
          error: response.error || 'Failed to create task'
        }));
        return null;
      }
    } catch (error: any) {
      setState(prev => ({
        ...prev,
        loading: false,
        error: error.message || 'Unknown error occurred'
      }));
      return null;
    }
  };

  // Update an existing task
  const updateExistingTask = async (taskId: string, taskData: TaskRequest) => {
    setState(prev => ({ ...prev, loading: true, error: null }));

    try {
      const response = await updateTask(userId, taskId, taskData);
      if (response.success && response.data) {
        setState(prev => ({
          ...prev,
          tasks: prev.tasks.map(task =>
            task.id === taskId
              ? {
                  ...response.data!,
                  createdAt: new Date(response.data!.createdAt),
                  updatedAt: new Date(response.data!.updatedAt)
                }
              : task
          ),
          loading: false
        }));
        return response.data;
      } else {
        setState(prev => ({
          ...prev,
          loading: false,
          error: response.error || 'Failed to update task'
        }));
        return null;
      }
    } catch (error: any) {
      setState(prev => ({
        ...prev,
        loading: false,
        error: error.message || 'Unknown error occurred'
      }));
      return null;
    }
  };

  // Delete a task
  const removeTask = async (taskId: string) => {
    setState(prev => ({ ...prev, loading: true, error: null }));

    try {
      const response = await deleteTask(userId, taskId);
      if (response.success) {
        setState(prev => ({
          ...prev,
          tasks: prev.tasks.filter(task => task.id !== taskId),
          loading: false
        }));
      } else {
        setState(prev => ({
          ...prev,
          loading: false,
          error: response.error || 'Failed to delete task'
        }));
      }
    } catch (error: any) {
      setState(prev => ({
        ...prev,
        loading: false,
        error: error.message || 'Unknown error occurred'
      }));
    }
  };

  // Toggle task completion
  const toggleCompletion = async (task: Task) => {
    setState(prev => ({ ...prev, loading: true, error: null }));

    try {
      const response = await toggleTaskCompletion(userId, task.id, !task.completed);
      if (response.success && response.data) {
        setState(prev => ({
          ...prev,
          tasks: prev.tasks.map(t =>
            t.id === task.id
              ? {
                  ...response.data!,
                  createdAt: new Date(response.data!.createdAt),
                  updatedAt: new Date(response.data!.updatedAt)
                }
              : t
          ),
          loading: false
        }));
        return response.data;
      } else {
        setState(prev => ({
          ...prev,
          loading: false,
          error: response.error || 'Failed to update task'
        }));
        return null;
      }
    } catch (error: any) {
      setState(prev => ({
        ...prev,
        loading: false,
        error: error.message || 'Unknown error occurred'
      }));
      return null;
    }
  };

  // Update filter
  const updateFilter = (status: 'all' | 'pending' | 'completed') => {
    setState(prev => ({
      ...prev,
      filter: { ...prev.filter, status }
    }));
  };

  return {
    state,
    loadTasks,
    createNewTask,
    updateExistingTask,
    removeTask,
    toggleCompletion,
    updateFilter
  };
}