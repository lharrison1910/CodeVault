import { useMutation } from "@tanstack/react-query";
import { useAlert } from "./useAlert";


const { setAlert } = useAlert();


export const useUploadDocuments = (file:File, mode:string,db:string) => useMutation({
    mutationKey: ['uploadDocs',file],
    mutationFn: async ()=>{
        
        const formData = new FormData()
        formData.append("file", file)
        formData.append("mode", mode)
        formData.append("database_name", db)

        
        const res = await fetch('/api/document/upload', {
            method: 'POST',
            body: formData
        })

        if(!res.ok){
            throw new Error("Failed to upload docs")
        }

        return await res.json()
    },
    onSuccess(data) {

        setAlert("Successfully uploaded documents","success")
        console.log(data)  
    },
    onError(data){
        setAlert(data.message, "error")
    }
})