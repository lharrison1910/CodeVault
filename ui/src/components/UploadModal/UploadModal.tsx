import { CloudUpload } from "@mui/icons-material";
import { Autocomplete, Box, Button, Checkbox, FormControlLabel, Modal, Select, styled, TextField, Typography } from "@mui/material"
import { useGetLibraries } from "../../hook/useGetLibraries";
import { useAlert } from "../../hook/useAlert";


const VisuallyHiddenInput = styled('input')({
    clipPath: 'inset(50%)',
    height: 1,
    overflow: 'hidden',
    position: 'absolute',
    bottom: 0,
    left: 0,
    whiteSpace: 'nowrap',
    width: 1,
});

const style = {
  position: 'absolute',
  top: '50%',
  left: '50%',
  transform: 'translate(-50%, -50%)',
  width: 400,
  bgcolor: 'background.paper',
  border: '2px solid #000',
  boxShadow: 24,
  p: 4,

  display:'flex',
  flexDirection: 'column',
  gap:2
};


const UploadModal = ({open, handleClose}:{open: boolean, handleClose: ()=> void})=>{

    const {data:libraries = [], isPending, error} = useGetLibraries()
    const {setAlert} = useAlert()

    if(isPending){
        return <Typography>...Loading</Typography>
    }

    if(error){
        setAlert(error.message, "error")
    }

    return <Modal open={open} onClose={handleClose} >
        <Box sx={style}>
             <FormControlLabel control={<Checkbox defaultChecked />} label="New Library?" />
            <Autocomplete options={libraries} renderInput={(params) => <TextField {...params} label="Library"/>}/>
            <Button 
                component="label"
                role={undefined}
                variant="contained"
                tabIndex={-1}
                startIcon={<CloudUpload />}
            >
                Hello threre
                <VisuallyHiddenInput
                    type="file"
                    onChange={( event) => console.log(event.target.files)}
                />
            </Button>
            <Button>Save</Button>
            <Button>Cancel</Button>
        </Box>
    </Modal>
}



export default UploadModal