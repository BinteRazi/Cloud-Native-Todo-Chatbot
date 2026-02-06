import React from 'react';
import { render, screen } from '@testing-library/react';
import DashboardPage from './page';

// Mock the components that are imported
jest.mock('../components/task/task-form', () => ({
  TaskForm: ({ onCancel }: { onCancel: () => void }) => (
    <div data-testid="task-form">
      <button onClick={onCancel}>Cancel</button>
    </div>
  ),
}));

jest.mock('../components/task/task-list', () => ({
  TaskList: () => <div data-testid="task-list">Task List</div>,
}));

jest.mock('../components/task/filter-bar', () => ({
  FilterBar: () => <div data-testid="filter-bar">Filter Bar</div>,
}));

jest.mock('../components/layout/header', () => ({
  Header: ({ userName }: { userName: string }) => (
    <header data-testid="header">{userName}</header>
  ),
}));

jest.mock('../components/layout/sidebar', () => ({
  Sidebar: ({ children }: { children: React.ReactNode }) => (
    <aside data-testid="sidebar">{children}</aside>
  ),
}));

jest.mock('../hooks/use-task', () => ({
  useTask: () => ({
    state: {
      tasks: [],
      filter: { status: 'all' },
    },
    loadTasks: jest.fn(),
    createNewTask: jest.fn(),
    toggleCompletion: jest.fn(),
    removeTask: jest.fn(),
    updateFilter: jest.fn(),
  }),
}));

describe('DashboardPage', () => {
  beforeEach(() => {
    // Reset mocks before each test
    jest.clearAllMocks();
  });

  it('renders the main components', () => {
    render(<DashboardPage />);

    // Check that header is rendered with demo user name
    expect(screen.getByTestId('header')).toBeInTheDocument();

    // Check that sidebar is rendered
    expect(screen.getByTestId('sidebar')).toBeInTheDocument();

    // Check that filter bar is rendered
    expect(screen.getByTestId('filter-bar')).toBeInTheDocument();

    // Check that task list is rendered
    expect(screen.getByTestId('task-list')).toBeInTheDocument();
  });

  it('displays the correct heading', () => {
    render(<DashboardPage />);

    // Find the main heading specifically by class
    const heading = screen.getByText('My Tasks', { selector: 'h2' });
    expect(heading).toBeInTheDocument();
  });

  it('shows pending and completed task counts', () => {
    render(<DashboardPage />);

    // With empty tasks array, should show 0 pending and 0 completed
    expect(screen.getByText('0 pending, 0 completed')).toBeInTheDocument();
  });
});