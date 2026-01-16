import { useState } from 'react';
import { FilterState } from '@/types';
import { TASK_STATUS_ALL, TASK_STATUS_PENDING, TASK_STATUS_COMPLETED } from '@/lib/constants';

export function useFilter(initialFilter: FilterState = {
  status: TASK_STATUS_ALL,
  searchQuery: null
}) {
  const [filter, setFilter] = useState<FilterState>(initialFilter);

  const updateStatusFilter = (status: 'all' | 'pending' | 'completed') => {
    setFilter(prev => ({
      ...prev,
      status
    }));
  };

  const updateSearchQuery = (searchQuery: string | null) => {
    setFilter(prev => ({
      ...prev,
      searchQuery
    }));
  };

  const resetFilters = () => {
    setFilter({
      status: TASK_STATUS_ALL,
      searchQuery: null
    });
  };

  return {
    filter,
    updateStatusFilter,
    updateSearchQuery,
    resetFilters
  };
}