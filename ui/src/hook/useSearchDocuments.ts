import { useQuery } from "@tanstack/react-query";
import { useGetLibraries } from "./useGetLibraries";

export interface SearchResult {
  id: number;
  title: string;
  snippet: string;
  library: string;
}

export const useSearchDocuments = (query: string) => {
  const { data: libraries = [] } = useGetLibraries();

  return useQuery<SearchResult[]>({
    queryKey: ["search", query, libraries],
    queryFn: async () => {
      const results = await Promise.all(
        libraries.map((lib: string) =>
          fetch(`/api/document/${lib}/search?q=${encodeURIComponent(query)}`)
            .then((res) => (res.ok ? res.json() : []))
            .then((items: { id: number; title: string; snippet: string }[]) =>
              items.map((item) => ({ ...item, library: lib })),
            )
            .catch(() => []),
        ),
      );

      return results.flat().slice(0, 5);
    },
    enabled: query.trim().length >= 2 && libraries.length > 0,
  });
};
