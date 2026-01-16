'use client';

import React from 'react';
import { Button } from '@/components/ui/button';
import { TASK_STATUS_ALL, TASK_STATUS_PENDING, TASK_STATUS_COMPLETED } from '@/lib/constants';

interface FilterBarProps {
  currentFilter: 'all' | 'pending' | 'completed';
  onFilterChange: (filter: 'all' | 'pending' | 'completed') => void;
}

export function FilterBar({ currentFilter, onFilterChange }: FilterBarProps) {
  return (
    <div className="flex flex-wrap gap-2 mb-4">
      <Button
        variant={currentFilter === 'all' ? 'default' : 'outline'}
        size="sm"
        onClick={() => onFilterChange('all')}
      >
        All Tasks
      </Button>
      <Button
        variant={currentFilter === 'pending' ? 'default' : 'outline'}
        size="sm"
        onClick={() => onFilterChange('pending')}
      >
        Pending
      </Button>
      <Button
        variant={currentFilter === 'completed' ? 'default' : 'outline'}
        size="sm"
        onClick={() => onFilterChange('completed')}
      >
        Completed
      </Button>
    </div>
  );
}