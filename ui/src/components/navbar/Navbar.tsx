import { AppBar, Autocomplete, TextField } from "@mui/material"

const Navbar = () => {
    return (
        <AppBar>
            <Autocomplete options={[]} renderInput={(params) => <TextField {...params} />}/>
        </AppBar>
    )
}

export default Navbar