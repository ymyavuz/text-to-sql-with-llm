import { useQuery } from '@tanstack/react-query';
import { queries } from '../services/api';
import type { Query } from '../types';

interface QueryResultProps {
  queryId: string;
}

export function QueryResult({ queryId }: QueryResultProps) {
  const { data: query, isLoading, error } = useQuery<Query>({
    queryKey: ['queries', queryId],
    queryFn: () => queries.getById(queryId),
  });

  if (isLoading) {
    return (
      <div className="text-center py-4">
        <svg className="animate-spin h-5 w-5 text-indigo-600 mx-auto" xmlns="http://www.w3.org/2000/svg" fill="none" viewBox="0 0 24 24">
          <circle className="opacity-25" cx="12" cy="12" r="10" stroke="currentColor" strokeWidth="4"></circle>
          <path className="opacity-75" fill="currentColor" d="M4 12a8 8 0 018-8V0C5.373 0 0 5.373 0 12h4zm2 5.291A7.962 7.962 0 014 12H0c0 3.042 1.135 5.824 3 7.938l3-2.647z"></path>
        </svg>
      </div>
    );
  }

  if (error) {
    return (
      <div className="text-center py-4 text-red-600">
        Failed to load query result
      </div>
    );
  }

  if (!query) {
    return (
      <div className="text-center py-4 text-gray-500">
        No query selected
      </div>
    );
  }

  return (
    <div className="space-y-4">
      <div className="bg-gray-50 rounded-md p-4">
        <h3 className="text-sm font-medium text-gray-900 mb-2">Natural Language Query</h3>
        <p className="text-gray-700">{query.natural_language}</p>
      </div>

      <div className="bg-gray-50 rounded-md p-4">
        <h3 className="text-sm font-medium text-gray-900 mb-2">Generated SQL</h3>
        <pre className="bg-gray-800 text-gray-100 p-4 rounded-md overflow-x-auto">
          <code>{query.sql_query}</code>
        </pre>
      </div>

      {query.result && (
        <>
          <div className="bg-gray-50 rounded-md p-4">
            <h3 className="text-sm font-medium text-gray-900 mb-2">Result</h3>
            <pre className="bg-white p-4 rounded-md border border-gray-200 overflow-x-auto">
              <code>{query.result}</code>
            </pre>
          </div>
          
          <div className="bg-gray-50 rounded-md p-4">
            <h3 className="text-sm font-medium text-gray-900 mb-2">Natural Language Result</h3>
            <div className="text-gray-700 space-y-2">
              {(() => {
                try {
                  const results = JSON.parse(query.result);
                  if (Array.isArray(results)) {
                    if (results.length === 0) return "No results found.";
                    return results.map((item, index) => (
                      <div key={index} className="flex">
                        <span className="mr-2">•</span>
                        <span>
                          {`${index + 1}, `}{Object.entries(item)
                            .filter(([key]) => key !== 'id')
                            .map(([key, value]) => `${value}`)
                            .join(", ")}
                        </span>
                      </div>
                    ));
                  }
                  return Object.entries(results)
                    .map(([key, value]) => `${value}`)
                    .join(", ");
                } catch (e) {
                  return query.result;
                }
              })()}
            </div>
          </div>
        </>
      )}
    </div>
  );
} 