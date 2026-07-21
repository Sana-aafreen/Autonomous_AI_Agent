from sqlalchemy.orm import Session

from app.database.models import Conversation


class ConversationMemory:
    """
    Simple conversation memory using SQLite.
    """

    def save(
        self,
        db: Session,
        request: str,
        document_path: str
    ):

        conversation = Conversation(
            request=request,
            document_path=document_path
        )

        db.add(conversation)

        db.commit()

        db.refresh(conversation)

        return conversation

    def get_recent(
        self,
        db: Session,
        limit: int = 5
    ):

        return (
            db.query(Conversation)
            .order_by(Conversation.id.desc())
            .limit(limit)
            .all()
        )