# Data Model: AI Chatbot Integration

## Conversation Entity
- **id**: string (UUID) - Primary key for conversation
- **user_id**: string - Foreign key referencing user from Better Auth
- **created_at**: datetime - Timestamp when conversation started
- **updated_at**: datetime - Timestamp when conversation was last updated
- **messages**: JSONB - Array of message objects with role, content, and timestamp
- **expires_at**: datetime - Timestamp when conversation should be automatically cleaned up (30 days from last activity)

## Message Entity
- **id**: integer - Auto-incrementing primary key
- **conversation_id**: string - Foreign key referencing conversation
- **role**: string (enum: 'user', 'assistant') - Identifies message sender
- **content**: string - The text content of the message
- **created_at**: datetime - Timestamp when message was created

## Relationships
- Conversation (1) → Messages (many) - One conversation contains many messages
- User (1) → Conversations (many) - One user can have many conversations

## Validation Rules
- conversation.user_id must match an existing user in the Better Auth system
- message.role must be either 'user' or 'assistant'
- message.content must not exceed 10,000 characters
- conversation_id in message must reference an existing conversation
- conversation.expires_at must be 30 days after created_at or updated_at

## State Transitions
- Conversation starts when user initiates first chat
- Conversation updates when new messages are added (updates updated_at)
- Conversation expires after 30 days of inactivity (automatic cleanup)
- Cleanup process removes expired conversations and associated messages