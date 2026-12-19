import { Accordion, AccordionDetails, AccordionSummary, Typography } from "@mui/material"

interface AccordionProps {
    db: string,
    expandedAccordion: string | null,
    handleExpandedChange: (newValue: string) => void
}


const AccordionList = ({db, expandedAccordion, handleExpandedChange}:AccordionProps) => {

    //fetch all the material for that db




    return (
        <Accordion expanded={expandedAccordion === db} onChange={() => handleExpandedChange(db)}>
            <AccordionSummary>
                 <Typography component="span">{db}</Typography>
            </AccordionSummary>
            <AccordionDetails>
                <Typography>This will be a list of titles from the fetch above. Need a way to fetch the page on click from the user</Typography>
            </AccordionDetails>
        </Accordion >

    )
}


export default AccordionList