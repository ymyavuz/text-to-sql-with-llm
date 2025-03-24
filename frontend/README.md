# Text to SQL Frontend

The frontend application for the Text to SQL project, built with React, TypeScript, and Vite.

## Features

- Modern and responsive UI with Tailwind CSS
- Real-time query execution and results display
- User authentication (login/register)
- Query history management
- Natural language results display

## Tech Stack

- React 18
- TypeScript
- Vite
- TanStack Query (React Query)
- Axios
- Tailwind CSS
- Heroicons

## Development

1. Install dependencies:
```bash
npm install
```

2. Start the development server:
```bash
npm run dev
```

3. Build for production:
```bash
npm run build
```

4. Preview production build:
```bash
npm run preview
```

## Project Structure

```
src/
├── components/     # React components
├── services/      # API services
├── types/         # TypeScript interfaces
└── App.tsx        # Main application component
```

## Environment Variables

Create a `.env.local` file in the root directory:

```env
VITE_API_URL=http://localhost:8000  # Backend API URL
```

## Available Scripts

- `npm run dev` - Start development server
- `npm run build` - Build for production
- `npm run preview` - Preview production build
- `npm run lint` - Run ESLint
