import { Box, Drawer } from "@mui/material"
import AccordionList from "./AccordianList"
import { useState } from "react";

const Sidebar = () => {

    const mockDocuments = ["react", "typescript", "mui"]
    const drawerWidth = 240;

    const [expandedAccordion, setExpandedAccordion] = useState<null | string>(null)

    const handleExpandedChange = (newValue:string) => {
        setExpandedAccordion(newValue === expandedAccordion? null : newValue)
    }

    //fetch all the libraries

    return (
        <Drawer variant="permanent" sx={{
            width: drawerWidth,
            flexShrink: 0,
            '& .MuiDrawer-paper': {
                width: drawerWidth,
                boxSizing: 'border-box',
            },
            }}
        >
        <Box sx={{gap: 2, display: 'flex', flexDirection: 'column'}}>
            {mockDocuments.map((doc) => (
                <AccordionList db={doc} expandedAccordion={expandedAccordion} handleExpandedChange={handleExpandedChange}/>
            ))}
        </Box>
        
        </Drawer>
    )
}

export default Sidebar