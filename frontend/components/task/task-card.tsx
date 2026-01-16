'use client';

import React from 'react';
import { motion } from 'framer-motion';
import { Checkbox } from '@/components/ui/checkbox';
import { Button } from '@/components/ui/button';
import { Trash2, Edit3 } from 'lucide-react';
import { Task } from '@/types';

interface TaskCardProps {
  task: Task;
  onToggle: (task: Task) => void;
  onDelete: (taskId: string) => void;
  onEdit: (task: Task) => void;
  className?: string;
}

export function TaskCard({
  task,
  onToggle,
  onDelete,
  onEdit,
  className = ''
}: TaskCardProps) {
  return (
    <motion.div
      layout
      initial={{ opacity: 0, y: 20 }}
      animate={{ opacity: 1, y: 0 }}
      exit={{ opacity: 0, y: -20 }}
      transition={{ duration: 0.2 }}
      className={`relative bg-white dark:bg-neutral-900/50 backdrop-blur-sm rounded-lg border border-gray-200 dark:border-gray-700 p-4 shadow-sm hover:shadow-md transition-all duration-200 hover:-translate-y-0.5 hover:shadow-lg ${className}`}
    >
      <div className="flex items-start gap-3">
        <Checkbox
          id={`task-${task.id}`}
          checked={task.completed}
          onCheckedChange={() => onToggle(task)}
          className="mt-1"
        />

        <div className="flex-1 min-w-0">
          <label
            htmlFor={`task-${task.id}`}
            className={`text-base font-medium cursor-pointer break-words ${
              task.completed
                ? 'text-neutral-500 dark:text-neutral-400 line-through'
                : 'text-neutral-900 dark:text-neutral-100'
            }`}
          >
            {task.title}
          </label>

          {task.description && (
            <p className="mt-1 text-sm text-neutral-600 dark:text-neutral-400 break-words" aria-label="Task description">
              {task.description}
            </p>
          )}

          <div className="mt-2 flex items-center gap-2 text-xs text-neutral-500 dark:text-neutral-400" role="group" aria-label="Task metadata">
            <span>Created: {new Date(task.createdAt).toLocaleDateString()}</span>
            {task.completed && (
              <span>Completed: {new Date(task.updatedAt).toLocaleDateString()}</span>
            )}
          </div>
        </div>

        <div className="flex gap-1">
          <Button
            variant="ghost"
            size="icon"
            onClick={() => onEdit(task)}
            aria-label="Edit task"
            className="h-8 w-8"
          >
            <Edit3 className="h-4 w-4" />
          </Button>
          <Button
            variant="ghost"
            size="icon"
            onClick={() => onDelete(task.id)}
            aria-label="Delete task"
            className="h-8 w-8 text-red-600 hover:text-red-700 dark:text-red-500 dark:hover:text-red-400"
          >
            <Trash2 className="h-4 w-4" />
          </Button>
        </div>
      </div>
    </motion.div>
  );
}