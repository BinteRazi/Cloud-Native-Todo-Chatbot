'use client';

import React from 'react';
import { motion, AnimatePresence } from 'framer-motion';
import { TaskCard } from './task-card';
import { Skeleton } from '@/components/ui/skeleton';
import { EmptyState } from './empty-state';
import { Task, TaskListState } from '@/types';

interface TaskListProps {
  state: TaskListState;
  onToggleTask: (task: Task) => void;
  onDeleteTask: (taskId: string) => void;
  onEditTask: (task: Task) => void;
  emptyMessage?: string;
}

export function TaskList({
  state,
  onToggleTask,
  onDeleteTask,
  onEditTask,
  emptyMessage = 'No tasks found. Add a new task to get started.'
}: TaskListProps) {
  if (state.loading) {
    return (
      <div className="space-y-4">
        {[...Array(3)].map((_, index) => (
          <Skeleton key={index} className="h-20 w-full" />
        ))}
      </div>
    );
  }

  if (state.error) {
    return (
      <div className="text-center py-8">
        <p className="text-red-600 dark:text-red-400">{state.error}</p>
      </div>
    );
  }

  if (state.tasks.length === 0) {
    return (
      <div className="py-12">
        <EmptyState
          title="No tasks found"
          description={emptyMessage}
        />
      </div>
    );
  }

  return (
    <AnimatePresence>
      <div className="space-y-3">
        {state.tasks.map((task) => (
          <motion.div
            key={task.id}
            layout
            initial={{ opacity: 0, scale: 0.8 }}
            animate={{ opacity: 1, scale: 1 }}
            exit={{ opacity: 0, scale: 0.8 }}
            transition={{ duration: 0.2 }}
          >
            <TaskCard
              task={task}
              onToggle={onToggleTask}
              onDelete={onDeleteTask}
              onEdit={onEditTask}
            />
          </motion.div>
        ))}
      </div>
    </AnimatePresence>
  );
}