import React, { useState } from 'react';
import { useMutation, useQueryClient } from '@tanstack/react-query';
import { queries } from '../services/api';

export function QueryInput() {
  const [query, setQuery] = useState('');
  const queryClient = useQueryClient();

  const mutation = useMutation({
    mutationFn: queries.create,
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ['queries'] });
      setQuery('');
    },
  });

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    if (!query.trim()) return;
    await mutation.mutate(query);
  };

  return (
    <div className="bg-white shadow rounded-lg p-6">
      <h2 className="text-lg font-medium text-gray-900 mb-6">Enter Your Query</h2>
      <form onSubmit={handleSubmit} className="space-y-6">
        <div>
          <textarea
            rows={4}
            name="query"
            id="query"
            value={query}
            onChange={(e) => setQuery(e.target.value)}
            className="shadow-sm focus:ring-indigo-500 focus:border-indigo-500 block w-full sm:text-sm border-2 border-gray-300 rounded-md p-4 resize-none"
            placeholder="Enter your query in natural language (e.g., 'Show me all users who signed up this month')"
          />
        </div>
        <div className="flex justify-end">
          <button
            type="submit"
            disabled={mutation.isPending}
            className={`inline-flex items-center px-6 py-2.5 border border-transparent text-sm font-medium rounded-md text-white 
              ${mutation.isPending 
                ? 'bg-indigo-400 cursor-not-allowed' 
                : 'bg-indigo-600 hover:bg-indigo-700 focus:outline-none focus:ring-2 focus:ring-offset-2 focus:ring-indigo-500'
              }`}
          >
            {mutation.isPending ? 'Converting...' : 'Convert to SQL'}
          </button>
        </div>
      </form>
      {mutation.isError && (
        <div className="mt-4 text-sm text-red-600 bg-red-50 p-4 rounded">
          {mutation.error.message || 'An error occurred while processing your query'}
        </div>
      )}
    </div>
  );
} 