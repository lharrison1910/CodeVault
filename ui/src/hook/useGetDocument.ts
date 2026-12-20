import { useQuery } from "@tanstack/react-query";

export const useGetDocument = (id: number) => useQuery({
    queryKey: ['getDocuments', id],
    queryFn:  () => 
        fetch(`/api/document/${id}`)
        .then((res) => res.text())
        .catch((error)=> {
            console.log(error) 
            throw new Error("Failed to fetch document ${id}")
        }),
    enabled: !!id
})