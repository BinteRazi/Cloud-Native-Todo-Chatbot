import { NextRequest } from 'next/server';
import { TaskResponse } from '../../../../../../types';
import { taskStorage } from '../../../../../../lib/task-storage';

export async function GET(
  request: NextRequest,
  { params }: { params: { userId: string; taskId: string } }
) {
  try {
    const { userId, taskId } = params;

    const task = taskStorage.getByUserIdAndId(userId, taskId);

    if (!task) {
      return Response.json(
        {
          success: false,
          error: 'Task not found',
          code: 'TASK_NOT_FOUND'
        },
        { status: 404 }
      );
    }

    return Response.json({
      success: true,
      data: task
    });
  } catch (error) {
    return Response.json(
      {
        success: false,
        error: 'Failed to fetch task',
        code: 'FETCH_TASK_ERROR'
      },
      { status: 500 }
    );
  }
}

export async function PUT(
  request: NextRequest,
  { params }: { params: { userId: string; taskId: string } }
) {
  try {
    const { userId, taskId } = params;
    const body = await request.json();

    const updatedTask = taskStorage.update(userId, taskId, {
      ...body,
      updatedAt: new Date().toISOString()
    });

    if (!updatedTask) {
      return Response.json(
        {
          success: false,
          error: 'Task not found',
          code: 'TASK_NOT_FOUND'
        },
        { status: 404 }
      );
    }

    return Response.json({
      success: true,
      data: updatedTask
    });
  } catch (error) {
    return Response.json(
      {
        success: false,
        error: 'Failed to update task',
        code: 'UPDATE_TASK_ERROR'
      },
      { status: 500 }
    );
  }
}

export async function DELETE(
  request: NextRequest,
  { params }: { params: { userId: string; taskId: string } }
) {
  try {
    const { userId, taskId } = params;

    const deleted = taskStorage.delete(userId, taskId);

    if (!deleted) {
      return Response.json(
        {
          success: false,
          error: 'Task not found',
          code: 'TASK_NOT_FOUND'
        },
        { status: 404 }
      );
    }

    return Response.json({
      success: true,
      data: null
    });
  } catch (error) {
    return Response.json(
      {
        success: false,
        error: 'Failed to delete task',
        code: 'DELETE_TASK_ERROR'
      },
      { status: 500 }
    );
  }
}