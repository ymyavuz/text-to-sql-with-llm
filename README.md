# Text to SQL with LLM

A modern web application that converts natural language queries to SQL using LLM technology. Built with FastAPI, React, and PostgreSQL.

## Features

- Convert natural language to SQL queries using OpenAI's GPT model
- Interactive web interface with real-time query execution
- User authentication system (register/login)
- Query history with the ability to view and delete past queries
- Natural language results display alongside raw SQL and JSON outputs
- PostgreSQL database with sample data for testing
- Modern UI with Tailwind CSS
- Responsive design

## Tech Stack

### Backend
- Python 3.8+
- FastAPI
- SQLAlchemy
- PostgreSQL
- OpenAI GPT API
- JWT Authentication
- Alembic for database migrations

### Frontend
- React 18
- TypeScript
- TanStack Query (React Query)
- Axios
- Tailwind CSS
- Heroicons

## Sample Data

The application comes with pre-populated sample data including:
- Products (Electronics, Appliances, Furniture)
- Customers
- Orders and Order Items

You can try queries like:
- "Show all products ordered by price"
- "Find customers who spent more than $500"
- "List all orders with their customer names"
- "Show total sales by category"
- "Find the most popular products"

## Setup Instructions

### Prerequisites

1. Install PostgreSQL 14+ and create a database
2. Get an OpenAI API key from https://platform.openai.com
3. Install Python 3.8+ and Node.js 16+

### Backend Setup

1. Navigate to the backend directory:
```bash
cd backend
```

2. Create and activate a virtual environment:
```bash
python -m venv venv
# On Windows:
.\venv\Scripts\activate
# On Unix or MacOS:
source venv/bin/activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Create a `.env` file in the backend directory:
```env
# PostgreSQL settings
POSTGRES_SERVER=localhost
POSTGRES_USER=postgres
POSTGRES_PASSWORD=your_password
POSTGRES_DB=text_to_sql

# OpenAI settings
OPENAI_API_KEY=your_openai_api_key
OPENAI_MODEL=gpt-3.5-turbo

# Security
SECRET_KEY=your_secret_key_here
```

### Frontend Setup

1. Navigate to the frontend directory:
```bash
cd frontend
```

2. Install dependencies:
```bash
npm install
```

## Running the Application

1. Start the backend server:
```bash
cd backend
.\venv\Scripts\activate  # On Windows
python -m uvicorn main:app --reload
```

2. Start the frontend development server:
```bash
cd frontend
npm run dev
```

3. Access the application:
- Frontend: http://localhost:5173
- Backend API: http://localhost:8000
- API Documentation: http://localhost:8000/docs

## Project Structure

```
.
├── backend/
│   ├── alembic/            # Database migrations
│   ├── app/
│   │   ├── api/           # API endpoints
│   │   ├── core/          # Core configurations
│   │   ├── db/            # Database models and sessions
│   │   ├── services/      # Business logic
│   │   └── schemas.py     # Pydantic models
│   ├── requirements.txt
│   └── main.py
├── frontend/
│   ├── src/
│   │   ├── components/    # React components
│   │   ├── services/      # API services
│   │   ├── types/         # TypeScript types
│   │   └── App.tsx
│   ├── package.json
│   └── index.html
└── README.md
```

## Contributing

1. Fork the repository
2. Create a new branch for your feature
3. Commit your changes
4. Push to your branch
5. Create a Pull Request

## License

MIT License 