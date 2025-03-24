import { useQuery, useMutation, useQueryClient } from '@tanstack/react-query';
import { queries } from '../services/api';
import { TrashIcon } from '@heroicons/react/24/outline';

interface QueryHistoryProps {
  onSelectQuery: (id: number | null) => void;
  selectedQuery: number | null;
  onDeleteQuery: () => void;
}

export function QueryHistory({ onSelectQuery, selectedQuery, onDeleteQuery }: QueryHistoryProps) {
  const queryClient = useQueryClient();
  
  const { data: queryHistory, isLoading, error } = useQuery({
    queryKey: ['queries'],
    queryFn: queries.getAll,
  });

  const deleteMutation = useMutation({
    mutationFn: queries.delete,
    onSuccess: () => {
      // Invalidate and refetch queries after deletion
      queryClient.invalidateQueries({ queryKey: ['queries'] });
      // Clear the selected query and query result
      onDeleteQuery();
    },
  });

  const handleDelete = async (id: number, e: React.MouseEvent) => {
    e.stopPropagation(); // Prevent triggering the parent button click
    if (window.confirm('Are you sure you want to delete this query?')) {
      await deleteMutation.mutate(id);
    }
  };

  if (isLoading) {
    return (
      <div className="bg-white shadow sm:rounded-lg p-4">
        <h2 className="text-lg font-medium text-gray-900">Query History</h2>
        <div className="mt-4">Loading...</div>
      </div>
    );
  }

  if (error) {
    return (
      <div className="bg-white shadow sm:rounded-lg p-4">
        <h2 className="text-lg font-medium text-gray-900">Query History</h2>
        <div className="mt-4 text-red-500">Error loading query history</div>
      </div>
    );
  }

  return (
    <div className="bg-white shadow sm:rounded-lg p-4">
      <h2 className="text-lg font-medium text-gray-900">Query History</h2>
      <div className="mt-4 space-y-4">
        {queryHistory?.map((query) => (
          <div
            key={query.id}
            className={`group relative w-full rounded-lg transition-colors ${
              selectedQuery === query.id
                ? 'bg-indigo-50 border-indigo-500'
                : 'hover:bg-gray-50 border-transparent'
            } border`}
          >
            <button
              onClick={() => onSelectQuery(query.id)}
              className="w-full text-left p-4 pr-12"
            >
              <p className="text-sm font-medium text-gray-900">{query.natural_language}</p>
              <p className="mt-1 text-xs text-gray-500">
                {new Date(query.created_at).toLocaleString()}
              </p>
            </button>
            <button
              onClick={(e) => handleDelete(query.id, e)}
              className="absolute right-2 top-1/2 -translate-y-1/2 p-2 text-gray-400 hover:text-red-500 opacity-0 group-hover:opacity-100 transition-opacity"
              title="Delete query"
            >
              <TrashIcon className="h-5 w-5" />
            </button>
          </div>
        ))}
        {queryHistory?.length === 0 && (
          <p className="text-gray-500 text-sm">No queries yet</p>
        )}
      </div>
    </div>
  );
} 