import { useQuery } from "@tanstack/react-query";

export const useGetDocuments = (lib: string) =>
  useQuery({
    queryKey: ["getDocuments", lib],
    queryFn: () =>
      fetch(`/api/document/${lib}`)
        .then((res) => res.json())
        .catch((error) => {
          console.log(error);
          throw new Error(`Failed to fetch documents for ${lib}`);
        }),
    enabled: !!lib,
  });
