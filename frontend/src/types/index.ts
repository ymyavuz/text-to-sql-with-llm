export interface AuthResponse {
  access_token: string;
  token_type: string;
  user: User;
}

export interface User {
  id: number;
  username: string;
  email?: string;
}

export interface Query {
  id: number;
  natural_language: string;
  sql_query: string;
  result: string;
  created_at: string;
  user_id: number;
}

export interface QueryResponse extends Query {
  user?: User;
} 