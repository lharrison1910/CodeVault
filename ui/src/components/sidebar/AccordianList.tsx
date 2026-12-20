import { Accordion, AccordionDetails, AccordionSummary, Button, Typography } from "@mui/material"
import { useGetDocuments } from "../../hook/useGetDocuments"
import { useState } from "react"

interface AccordionProps {
    db: string,
    expandedAccordion: string | null,
    handleExpandedChange: (newValue: string) => void
}

const AccordionList = ({db, expandedAccordion, handleExpandedChange}:AccordionProps) => {
    const [selectedDoc, setSelectedDoc] = useState()

    const {data: documents, isPending, error} = useGetDocuments(db)


    if(isPending) (<Typography>Loading ...</Typography>)
    
    if(error) (<Typography>Error has occured: {error.message}</Typography>)

    return (
        <Accordion expanded={expandedAccordion === db} onChange={() => handleExpandedChange(db)}>
            <AccordionSummary>
                 <Typography component="span">{db}</Typography>
            </AccordionSummary>
            <AccordionDetails>
                {documents.map((doc) => (
                    <Button key={doc.id}>{doc.title}</Button>
                ))}
            </AccordionDetails>
        </Accordion >

    )
}


export default AccordionList