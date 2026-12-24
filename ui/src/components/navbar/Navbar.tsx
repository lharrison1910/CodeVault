import { AppBar, Autocomplete, Button, TextField } from "@mui/material"
import UploadModal from "../UploadModal/UploadModal"
import { useState } from "react"



const Navbar = () => {
    
    const [open, setOpen] = useState(false)

    const handleClose = () => {
        setOpen(!open)
    }

    return (<>
        <AppBar position="static" sx={{ gridColumn: '1 / -1', display: "flex", flexDirection: 'row', p:1, justifyContent: 'space-between' }}>
            <Autocomplete options={[]} renderInput={(params) => <TextField {...params} />} sx={{width: '45%'}}/>
            <Button onClick={()=>handleClose()}>Upload .Zip</Button>

        </AppBar>
            <UploadModal open={open} handleClose={handleClose} />
            </>
    )
}

export default Navbar