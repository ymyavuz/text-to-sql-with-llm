from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List, Optional
from pydantic import BaseModel
from app.db.session import get_db
from app.services.openai_service import convert_to_sql
from app.db.base import Query
from app.core.config import settings

router = APIRouter()

class QueryRequest(BaseModel):
    natural_language: str
    table_schema: Optional[str] = None

class QueryResponse(BaseModel):
    id: int
    natural_language: str
    sql_query: str
    executed: bool
    execution_result: Optional[str]
    error_message: Optional[str]

    class Config:
        from_attributes = True

@router.post("/convert", response_model=QueryResponse)
async def convert_to_sql(
    request: QueryRequest,
    db: Session = Depends(get_db)
):
    try:
        # Generate SQL using LLM
        sql_query = await text_to_sql_service.generate_sql(
            request.natural_language,
            request.table_schema
        )
        
        # Create query record
        db_query = Query(
            natural_language=request.natural_language,
            sql_query=sql_query
        )
        db.add(db_query)
        db.commit()
        db.refresh(db_query)
        
        return db_query
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.post("/execute/{query_id}", response_model=QueryResponse)
async def execute_query(
    query_id: int,
    db: Session = Depends(get_db)
):
    query = db.query(Query).filter(Query.id == query_id).first()
    if not query:
        raise HTTPException(status_code=404, detail="Query not found")
    
    try:
        # Connect to PostgreSQL
        conn = psycopg2.connect(
            dbname=settings.POSTGRES_DB,
            user=settings.POSTGRES_USER,
            password=settings.POSTGRES_PASSWORD,
            host=settings.POSTGRES_SERVER
        )
        
        # Execute query
        with conn.cursor() as cur:
            cur.execute(query.sql_query)
            results = cur.fetchall()
            
            # Convert results to string representation
            result_str = "\n".join([str(row) for row in results])
            
            # Update query record
            query.executed = True
            query.execution_result = result_str
            db.commit()
            
        conn.close()
        return query
        
    except Exception as e:
        query.error_message = str(e)
        db.commit()
        raise HTTPException(status_code=400, detail=str(e))

@router.get("/history", response_model=List[QueryResponse])
def get_query_history(
    db: Session = Depends(get_db),
    skip: int = 0,
    limit: int = 10
):
    queries = db.query(Query).order_by(Query.created_at.desc()).offset(skip).limit(limit).all()
    return queries 