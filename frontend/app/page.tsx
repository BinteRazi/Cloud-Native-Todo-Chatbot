'use client';

import React, { useState } from 'react';
import { motion } from 'framer-motion';
import { TaskForm } from '@/components/task/task-form';
import { TaskList } from '@/components/task/task-list';
import { FilterBar } from '@/components/task/filter-bar';
import { Header } from '@/components/layout/header';
import { Sidebar } from '@/components/layout/sidebar';
import { useTask } from '@/hooks/use-task';
import { TaskFormData } from '@/types';
import { PlusCircle } from 'lucide-react';
import { Button } from '@/components/ui/button';

export default function DashboardPage() {
  // For demo purposes, using a static user ID
  const userId = 'demo-user-id';
  const { state, loadTasks, createNewTask, toggleCompletion, removeTask, updateFilter } = useTask(userId);
  const [showAddTaskForm, setShowAddTaskForm] = useState(false);
  const [editingTask, setEditingTask] = useState<any>(null); // In a real app, this would be strongly typed

  // Load tasks on initial render
  React.useEffect(() => {
    loadTasks(state.filter.status as any);
  }, []);

  // Handle filter changes
  const handleFilterChange = (status: 'all' | 'pending' | 'completed') => {
    updateFilter(status);
    loadTasks(status);
  };

  // Handle adding a new task
  const handleAddTask = async (formData: TaskFormData) => {
    const result = await createNewTask({
      title: formData.title,
      description: formData.description || null,
      completed: false
    });

    if (result) {
      setShowAddTaskForm(false);
      setEditingTask(null);
    }
  };

  // Handle toggling task completion
  const handleToggleTask = async (task: any) => {
    await toggleCompletion(task);
  };

  // Handle deleting a task
  const handleDeleteTask = async (taskId: string) => {
    await removeTask(taskId);
  };

  // Handle editing a task
  const handleEditTask = (task: any) => {
    setEditingTask(task);
    setShowAddTaskForm(true);
  };

  return (
    <div className="min-h-screen bg-background">
      <Header
        onAddTaskClick={() => {
          setShowAddTaskForm(true);
          setEditingTask(null);
        }}
        userName="Demo User"
        onLogout={() => console.log('Logout clicked')}
      />

      <div className="flex">
        <Sidebar className="hidden md:block">
          <nav className="space-y-2">
            <Button variant="ghost" className="w-full justify-start">
              Dashboard
            </Button>
            <Button variant="ghost" className="w-full justify-start">
              My Tasks
            </Button>
            <Button variant="ghost" className="w-full justify-start">
              Completed
            </Button>
            <Button variant="ghost" className="w-full justify-start">
              Settings
            </Button>
          </nav>
        </Sidebar>

        <main className="flex-1 md:ml-64 p-4 md:p-8">
          <div className="max-w-4xl mx-auto">
            <div className="mb-8">
              <h2 className="text-2xl font-bold tracking-tight">My Tasks</h2>
              <p className="text-muted-foreground">
                {state.tasks.filter(t => !t.completed).length} pending, {state.tasks.filter(t => t.completed).length} completed
              </p>
            </div>

            <FilterBar
              currentFilter={state.filter.status as any}
              onFilterChange={handleFilterChange}
            />

            {showAddTaskForm && (
              <motion.div
                initial={{ opacity: 0, y: -20 }}
                animate={{ opacity: 1, y: 0 }}
                exit={{ opacity: 0, y: -20 }}
                className="mb-6 p-4 bg-white dark:bg-neutral-800 rounded-lg border border-gray-200 dark:border-gray-700"
              >
                <h3 className="text-lg font-medium mb-4">
                  {editingTask ? 'Edit Task' : 'Add New Task'}
                </h3>
                <TaskForm
                  onSubmit={handleAddTask}
                  onCancel={() => {
                    setShowAddTaskForm(false);
                    setEditingTask(null);
                  }}
                  initialData={editingTask ? {
                    title: editingTask.title,
                    description: editingTask.description || ''
                  } : undefined}
                  submitLabel={editingTask ? 'Update Task' : 'Add Task'}
                />
              </motion.div>
            )}

            <TaskList
              state={state}
              onToggleTask={handleToggleTask}
              onDeleteTask={handleDeleteTask}
              onEditTask={handleEditTask}
            />
          </div>
        </main>
      </div>
    </div>
  );
}