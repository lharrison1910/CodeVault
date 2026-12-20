import { Box, Drawer, Typography } from "@mui/material"
import AccordionList from "./AccordianList"
import { useState } from "react";
import { useGetLibraries } from "../../hook/useGetLibraries";

const Sidebar = () => {

    const {data:libraries, isPending, error} = useGetLibraries()

    const drawerWidth = 240;

    const [expandedAccordion, setExpandedAccordion] = useState<null | string>(null)

    const handleExpandedChange = (newValue:string) => {
        setExpandedAccordion(newValue === expandedAccordion? null : newValue)
    }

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
            {isPending ? 
                <Typography>Loading....</Typography> :
                libraries.map((lib:string) => (
                    <AccordionList 
                        db={lib} 
                        expandedAccordion={expandedAccordion} 
                        handleExpandedChange={handleExpandedChange}
                    />
                ))
            }
        </Box>
        
        </Drawer>
    )
}

export default Sidebar