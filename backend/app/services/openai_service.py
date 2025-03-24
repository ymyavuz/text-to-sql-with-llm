from openai import OpenAI
from ..config import settings
import httpx

client = OpenAI(
    api_key=settings.OPENAI_API_KEY,
    http_client=httpx.Client()
)

# Database schema description
SCHEMA_DESCRIPTION = """
Available tables and their schemas:

1. products
   - id: integer (primary key)
   - name: string
   - description: text
   - price: decimal(10,2)
   - category: string
   - stock: integer
   - created_at: timestamp

2. customers
   - id: integer (primary key)
   - name: string
   - email: string (unique)
   - phone: string
   - address: text
   - created_at: timestamp

3. orders
   - id: integer (primary key)
   - customer_id: integer (foreign key to customers.id)
   - total_amount: decimal(10,2)
   - status: string
   - created_at: timestamp

4. order_items
   - id: integer (primary key)
   - order_id: integer (foreign key to orders.id)
   - product_id: integer (foreign key to products.id)
   - quantity: integer
   - unit_price: decimal(10,2)

Relationships:
- customers have many orders
- orders belong to customers
- orders have many order_items
- order_items belong to orders and products
- products have many order_items
"""

def convert_to_sql(natural_language: str) -> str:
    """
    Convert natural language query to SQL using OpenAI's API.
    """
    prompt = f"""Given the following database schema:

{SCHEMA_DESCRIPTION}

Convert this natural language query to a PostgreSQL SQL query:
"{natural_language}"

Requirements:
1. Return ONLY the SQL query without any explanation or additional text
2. Use proper JOIN statements when querying across related tables
3. Use meaningful table aliases when joining multiple tables
4. Include appropriate WHERE clauses for filtering
5. Format dates using ISO format (YYYY-MM-DD)
6. Handle aggregations (COUNT, SUM, AVG, etc.) appropriately
7. Use proper GROUP BY and HAVING clauses when needed
8. Order results appropriately based on the context
9. Limit results to 100 rows by default unless specified otherwise

Example queries and their SQL:
1. "Show all customers" ->
   SELECT * FROM customers LIMIT 100;

2. "List products with price over $500" ->
   SELECT * FROM products WHERE price > 500 ORDER BY price DESC LIMIT 100;

3. "Show total orders per customer" ->
   SELECT c.name, COUNT(o.id) as total_orders, SUM(o.total_amount) as total_spent
   FROM customers c
   LEFT JOIN orders o ON c.id = o.customer_id
   GROUP BY c.id, c.name
   ORDER BY total_orders DESC
   LIMIT 100;

Now, convert this query: "{natural_language}"
Remember to return ONLY the SQL query without any other text."""
    
    response = client.chat.completions.create(
        model=settings.OPENAI_MODEL,
        messages=[
            {"role": "system", "content": "You are a SQL expert. Convert natural language to SQL queries accurately and securely."},
            {"role": "user", "content": prompt}
        ],
        temperature=0.3,
        max_tokens=500
    )
    
    return response.choices[0].message.content.strip() 