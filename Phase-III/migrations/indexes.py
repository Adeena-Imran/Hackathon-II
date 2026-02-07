"""
Database migration script to add indexes for efficient conversation and message queries
"""
from sqlmodel import Session, select
from alembic import op
import sqlalchemy as sa

# Add indexes for efficient querying
def upgrade():
    # Create indexes for conversations table
    op.create_index('idx_conversation_user_id', 'conversation', ['user_id'])
    op.create_index('idx_conversation_updated_at', 'conversation', ['updated_at'])

    # Create indexes for messages table
    op.create_index('idx_message_conversation_id', 'message', ['conversation_id'])
    op.create_index('idx_message_user_id', 'message', ['user_id'])
    op.create_index('idx_message_conversation_user', 'message', ['conversation_id', 'user_id'])
    op.create_index('idx_message_timestamp', 'message', ['timestamp'])


def downgrade():
    # Drop indexes
    op.drop_index('idx_conversation_user_id')
    op.drop_index('idx_conversation_updated_at')

    op.drop_index('idx_message_conversation_id')
    op.drop_index('idx_message_user_id')
    op.drop_index('idx_message_conversation_user')
    op.drop_index('idx_message_timestamp')