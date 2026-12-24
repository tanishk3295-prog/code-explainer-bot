from sqlalchemy import Column, Integer, Text, DateTime, func
from sqlalchemy.orm import declarative_base

Base = declarative_base()


class CodeHistory(Base):
    __tablename__ = "code_history"

    id = Column(Integer, primary_key=True, index=True)
    code = Column(Text, nullable=False)
    explanation = Column(Text, nullable=False)
    created_at = Column(
        DateTime,
        server_default=func.now()
    )