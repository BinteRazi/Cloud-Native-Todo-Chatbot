"""
Script to clean up expired conversations from the database.

This script deletes conversations that have exceeded their 30-day retention period.
It should be run periodically (e.g., daily) as a cron job or scheduled task.
"""

import sys
import os
from datetime import datetime
from sqlmodel import Session, create_engine, select

# Add the app directory to the path so we can import our models
sys.path.append(os.path.join(os.path.dirname(__file__), '..'))

from app.models.conversation import Conversation, Message
from app.database import DATABASE_URL


def cleanup_expired_conversations():
    """
    Delete expired conversations and their associated messages.
    """
    # Create database engine
    engine = create_engine(DATABASE_URL)

    with Session(engine) as session:
        # Find expired conversations
        expired_time = datetime.utcnow()
        expired_conversations = session.exec(
            select(Conversation).where(Conversation.expires_at < expired_time)
        ).all()

        print(f"Found {len(expired_conversations)} expired conversations to clean up.")

        for conversation in expired_conversations:
            print(f"Deleting conversation {conversation.id}...")

            # Delete all messages associated with this conversation
            messages = session.exec(
                select(Message).where(Message.conversation_id == conversation.id)
            ).all()

            for message in messages:
                session.delete(message)

            # Delete the conversation itself
            session.delete(conversation)

        # Commit the changes
        session.commit()
        print(f"Cleaned up {len(expired_conversations)} expired conversations.")


if __name__ == "__main__":
    cleanup_expired_conversations()