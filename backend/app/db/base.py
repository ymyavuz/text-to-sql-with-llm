from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy import Column, Integer, String, DateTime, Text
from datetime import datetime

Base = declarative_base()

class Query(Base):
    __tablename__ = "queries"

    id = Column(Integer, primary_key=True, index=True)
    natural_language = Column(Text, nullable=False)
    sql_query = Column(Text, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)
    executed = Column(bool, default=False)
    execution_result = Column(Text, nullable=True)
    error_message = Column(Text, nullable=True) 