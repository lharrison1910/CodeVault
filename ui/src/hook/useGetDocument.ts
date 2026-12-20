import { useQuery } from "@tanstack/react-query";

export const useGetDocument = (lib: string, id: number) =>
  useQuery({
    queryKey: ["getDocuments", lib, id],
    queryFn: () =>
      fetch(`/api/document/${lib}/${id}`)
        .then((res) => res.text())
        .catch((error) => {
          console.log(error);
          throw new Error("Failed to fetch document ${id}");
        }),
    enabled: !!id,
  });
