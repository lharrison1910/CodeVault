import { useQuery } from "@tanstack/react-query";

export const useGetLibraries = () =>
  useQuery({
    queryKey: ["getLibraries"],
    queryFn: () =>
      fetch("/api/library/")
        .then((res) => res.json())
        .catch((error) => {
          console.log(error);
          throw new Error("Failed to fetch libraries");
        }),
  });
