import { NextRequest } from 'next/server';
import { TaskResponse } from '../../../../../../../types';
import { taskStorage } from '../../../../../../../lib/task-storage';

export async function PATCH(
  request: NextRequest,
  { params }: { params: { userId: string; taskId: string } }
) {
  try {
    const { userId, taskId } = params;
    const body = await request.json();
    const { completed } = body;

    const updatedTask = taskStorage.updateCompletion(userId, taskId, !!completed);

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
        error: 'Failed to update task completion',
        code: 'UPDATE_COMPLETION_ERROR'
      },
      { status: 500 }
    );
  }
}