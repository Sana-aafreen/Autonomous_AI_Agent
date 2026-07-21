from pydantic import BaseModel


class DocumentContent(BaseModel):
    title: str
    content: str