import { useMutation, useQueryClient } from "@tanstack/react-query";
import { useAlert } from "./useAlert";

interface UploadParams {
    file: File;
    mode: "create" | "existing";
    db: string;
}

export const useUploadDocuments = () => {
    const { setAlert } = useAlert();
    const queryClient = useQueryClient();

    return useMutation({
        mutationKey: ["uploadDocs"],
        mutationFn: async ({ file, mode, db }: UploadParams) => {
            const formData = new FormData();
            formData.append("file", file);
            formData.append("mode", mode);
            formData.append("database_name", db);

            const res = await fetch("/api/document/upload", {
                method: "POST",
                body: formData,
            });

            if (!res.ok) {
                const body = await res.json().catch(() => ({}));
                throw new Error(body.detail ?? "Failed to upload documents");
            }

            return await res.json();
        },
        onSuccess() {
            setAlert("Documents uploaded successfully", "success");
            queryClient.invalidateQueries({ queryKey: ["getLibraries"] });
        },
        onError(error) {
            setAlert(error.message, "error");
        },
    });
};
