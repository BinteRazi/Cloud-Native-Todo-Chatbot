import { NextRequest } from 'next/server';
import { TaskResponse } from '../../../../../types';
import { taskStorage } from '../../../../../lib/task-storage';

export async function GET(request: NextRequest, { params }: { params: { userId: string } }) {
  try {
    const { userId } = params;

    // Extract status query parameter
    const url = new URL(request.url);
    const status = url.searchParams.get('status') as 'all' | 'pending' | 'completed' || 'all';

    // Filter tasks by userId and status
    let filteredTasks;
    if (status === 'all') {
      filteredTasks = taskStorage.getAll(userId);
    } else {
      filteredTasks = taskStorage.filterByStatus(userId, status);
    }

    return Response.json({
      success: true,
      data: filteredTasks
    });
  } catch (error) {
    return Response.json(
      {
        success: false,
        error: 'Failed to fetch tasks',
        code: 'FETCH_TASKS_ERROR'
      },
      { status: 500 }
    );
  }
}

export async function POST(request: NextRequest, { params }: { params: { userId: string } }) {
  try {
    const { userId } = params;
    const body = await request.json();

    const newTask: TaskResponse = {
      id: Date.now().toString(), // In a real app, use a proper UUID generator
      title: body.title,
      description: body.description,
      completed: body.completed || false,
      createdAt: new Date().toISOString(),
      updatedAt: new Date().toISOString(),
      userId
    };

    taskStorage.create(newTask);

    return Response.json({
      success: true,
      data: newTask
    });
  } catch (error) {
    return Response.json(
      {
        success: false,
        error: 'Failed to create task',
        code: 'CREATE_TASK_ERROR'
      },
      { status: 500 }
    );
  }
}