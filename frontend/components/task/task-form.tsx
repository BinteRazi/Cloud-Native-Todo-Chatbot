'use client';

import React, { useState } from 'react';
import { Button } from '@/components/ui/button';
import { Input } from '@/components/ui/input';
import { Textarea } from '@/components/ui/textarea';
import { Label } from '@/components/ui/label';
import { TaskFormData } from '@/types';

interface TaskFormProps {
  onSubmit: (formData: TaskFormData) => void;
  onCancel?: () => void;
  initialData?: Partial<TaskFormData>;
  submitLabel?: string;
  cancelLabel?: string;
}

export function TaskForm({
  onSubmit,
  onCancel,
  initialData = {},
  submitLabel = 'Add Task',
  cancelLabel = 'Cancel'
}: TaskFormProps) {
  const [formData, setFormData] = useState<TaskFormData>({
    title: initialData.title || '',
    description: initialData.description || '',
    isSubmitting: false,
    error: null,
    ...initialData
  });

  const handleChange = (e: React.ChangeEvent<HTMLInputElement | HTMLTextAreaElement>) => {
    const { name, value } = e.target;
    setFormData(prev => ({
      ...prev,
      [name]: value,
      error: null // Clear error when user starts typing
    }));
  };

  const handleSubmit = (e: React.FormEvent) => {
    e.preventDefault();
    onSubmit(formData);
  };

  return (
    <form onSubmit={handleSubmit} className="space-y-4">
      <div className="space-y-2">
        <Label htmlFor="title">Title *</Label>
        <Input
          id="title"
          name="title"
          value={formData.title}
          onChange={handleChange}
          placeholder="Enter task title"
          required
          disabled={formData.isSubmitting}
          aria-required="true"
          aria-describedby={formData.error ? "task-form-error" : undefined}
        />
      </div>

      <div className="space-y-2">
        <Label htmlFor="description">Description</Label>
        <Textarea
          id="description"
          name="description"
          value={formData.description}
          onChange={handleChange}
          placeholder="Enter task description (optional)"
          disabled={formData.isSubmitting}
          aria-describedby={formData.error ? "task-form-error" : undefined}
        />
      </div>

      {formData.error && (
        <div id="task-form-error" className="text-sm text-red-600 dark:text-red-400" role="alert">
          {formData.error}
        </div>
      )}

      <div className="flex justify-end gap-2 pt-2">
        {onCancel && (
          <Button
            type="button"
            variant="outline"
            onClick={onCancel}
            disabled={formData.isSubmitting}
          >
            {cancelLabel}
          </Button>
        )}
        <Button
          type="submit"
          disabled={formData.isSubmitting || !formData.title.trim()}
        >
          {formData.isSubmitting ? 'Saving...' : submitLabel}
        </Button>
      </div>
    </form>
  );
}