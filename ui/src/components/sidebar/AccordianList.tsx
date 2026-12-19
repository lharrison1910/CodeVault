import { Accordion, AccordionDetails, AccordionSummary, Button, Typography } from "@mui/material"
import { useEffect, useState } from "react"

interface AccordionProps {
    db: string,
    expandedAccordion: string | null,
    handleExpandedChange: (newValue: string) => void
}


const AccordionList = ({db, expandedAccordion, handleExpandedChange}:AccordionProps) => {
    const [documents, setDocuments] = useState([])


    useEffect(
        () => {
            fetch(`http://localhost:3000/docuements/${db}`)
                .then((res) => res.json())
                .then((data) => setDocuments(data))
                .catch((error) => console.log(error))
        },[db]
    )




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