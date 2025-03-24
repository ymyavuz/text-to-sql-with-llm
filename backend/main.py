from fastapi import FastAPI, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm, OAuth2PasswordBearer
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from datetime import timedelta, datetime
import json
from decimal import Decimal
from jose import JWTError, jwt
from passlib.context import CryptContext

from app import models, schemas, auth
from app.database import engine, get_db, drop_all_tables
from app.config import settings
from app.services.openai_service import convert_to_sql
from app.db_init import init_db

class CustomJSONEncoder(json.JSONEncoder):
    def default(self, obj):
        if isinstance(obj, Decimal):
            return str(obj)
        if isinstance(obj, datetime):
            return obj.isoformat()
        if isinstance(obj, timedelta):
            return str(obj)
        try:
            return dict(obj)
        except:
            try:
                return str(obj)
            except:
                return None
        return super(CustomJSONEncoder, self).default(obj)

def process_query_results(rows):
    """Process query results and handle any data type conversions"""
    processed_rows = []
    for row in rows:
        processed_row = {}
        for k, v in row.items():
            if isinstance(v, (datetime, Decimal)):
                processed_row[k] = str(v)
            else:
                processed_row[k] = v
        processed_rows.append(processed_row)
    return processed_rows

# Drop all tables and recreate them
drop_all_tables()
models.Base.metadata.create_all(bind=engine)

# Initialize the database with sample data
def initialize_db():
    db = next(get_db())
    try:
        init_db(db)
    finally:
        db.close()

initialize_db()

app = FastAPI(title="Text to SQL API")

# Configure CORS - must be before any routes
origins = [
    "http://localhost:5173",  # React dev server
    "http://localhost:3000",  # Alternative React port
    "http://127.0.0.1:5173",  # React dev server alternative URL
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
    expose_headers=["*"],
)

# Password hashing
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="token")

@app.post("/auth/register", response_model=schemas.User)
def register_user(user: schemas.UserCreate, db: Session = Depends(get_db)):
    db_user = db.query(models.User).filter(models.User.username == user.username).first()
    if db_user:
        raise HTTPException(status_code=400, detail="Username already registered")
    
    hashed_password = auth.get_password_hash(user.password)
    db_user = models.User(
        username=user.username,
        hashed_password=hashed_password
    )
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user

@app.post("/token", response_model=schemas.Token)
async def login(form_data: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):
    user = db.query(models.User).filter(models.User.username == form_data.username).first()
    if not user or not verify_password(form_data.password, user.hashed_password):
        raise HTTPException(
            status_code=401,
            detail="Incorrect username or password",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    access_token = create_access_token(data={"sub": user.username})
    return {
        "access_token": access_token,
        "token_type": "bearer",
        "user": {
            "id": user.id,
            "username": user.username
        }
    }

@app.get("/users/me", response_model=schemas.User)
async def read_users_me(current_user: models.User = Depends(auth.get_current_user)):
    return current_user

def verify_password(plain_password, hashed_password):
    return pwd_context.verify(plain_password, hashed_password)

def get_password_hash(password):
    return pwd_context.hash(password)

def create_access_token(data: dict):
    to_encode = data.copy()
    expire = datetime.utcnow() + timedelta(minutes=30)
    to_encode.update({"exp": expire})
    encoded_jwt = jwt.encode(to_encode, settings.SECRET_KEY, algorithm="HS256")
    return encoded_jwt

@app.post("/queries", response_model=schemas.Query)
def create_query(
    query: schemas.QueryCreate,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(auth.get_current_user)
):
    try:
        # Convert natural language to SQL
        sql_query = convert_to_sql(query.natural_language)
        
        # Execute the SQL query with proper error handling
        try:
            # Use text() to properly handle SQL execution
            from sqlalchemy import text
            result = db.execute(text(sql_query))
            rows = result.mappings().all()
            # Process the results to handle all data types
            result_data = process_query_results(rows)
        except Exception as e:
            # If query execution fails, store the error but don't raise it
            result_data = {"error": str(e)}
        
        # Create query record
        db_query = models.Query(
            natural_language=query.natural_language,
            sql_query=sql_query,
            result=json.dumps(result_data, cls=CustomJSONEncoder),
            user_id=current_user.id
        )
        db.add(db_query)
        db.commit()
        db.refresh(db_query)
        return db_query
        
    except Exception as e:
        # Log the error for debugging
        print(f"Error processing query: {str(e)}")
        raise HTTPException(
            status_code=500,
            detail=f"Error processing query: {str(e)}"
        )

@app.get("/queries", response_model=list[schemas.Query])
def get_queries(
    skip: int = 0,
    limit: int = 10,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(auth.get_current_user)
):
    queries = db.query(models.Query)\
        .filter(models.Query.user_id == current_user.id)\
        .offset(skip)\
        .limit(limit)\
        .all()
    return queries

@app.get("/queries/{query_id}", response_model=schemas.QueryResponse)
def get_query(
    query_id: int,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(auth.get_current_user)
):
    query = db.query(models.Query)\
        .filter(models.Query.id == query_id)\
        .filter(models.Query.user_id == current_user.id)\
        .first()
    if query is None:
        raise HTTPException(status_code=404, detail="Query not found")
    return query

@app.delete("/queries/{query_id}")
def delete_query(
    query_id: int,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(auth.get_current_user)
):
    # Find the query
    query = db.query(models.Query)\
        .filter(models.Query.id == query_id)\
        .filter(models.Query.user_id == current_user.id)\
        .first()
    
    # Check if query exists and belongs to current user
    if query is None:
        raise HTTPException(status_code=404, detail="Query not found")
    
    # Delete the query
    db.delete(query)
    db.commit()
    
    return {"message": "Query deleted successfully"} 