import { CloudUpload } from "@mui/icons-material";
import {
  Autocomplete,
  Box,
  Button,
  Checkbox,
  FormControlLabel,
  Modal,
  styled,
  TextField,
  Typography,
} from "@mui/material";
import { useGetLibraries } from "../../hook/useGetLibraries";
import { useState } from "react";
import { useUploadDocuments } from "../../hook/useUploadDocuments";

const VisuallyHiddenInput = styled("input")({
  clipPath: "inset(50%)",
  height: 1,
  overflow: "hidden",
  position: "absolute",
  bottom: 0,
  left: 0,
  whiteSpace: "nowrap",
  width: 1,
});

const style = {
  position: "absolute",
  top: "50%",
  left: "50%",
  transform: "translate(-50%, -50%)",
  width: 400,
  bgcolor: "background.paper",
  border: "2px solid #000",
  boxShadow: 24,
  p: 4,

  display: "flex",
  flexDirection: "column",
  gap: 2,
};

interface UploadModalProps {
  open: boolean;
  handleClose: () => void;
}

const UploadModal = ({ open, handleClose }: UploadModalProps) => {
  const { data: libraries = [], isPending, error } = useGetLibraries();
  const { mutate: saveUpload } = useUploadDocuments();
  const [mode, setMode] = useState<string>("create");
  const [library, setLibrary] = useState<string>("");
  const [file, setFile] = useState<File>();

  const handleUpload = (files: FileList | null) => {
    if (files) {
      setFile(files[0]);
    }
  };

  const handleCheck = (value: boolean) => {
    setMode(value ? "create" : "existing");
  };

  const handleLibraryChange = (newValue: string | null) => {
    setLibrary(newValue ?? "");
  };

  const handleSave = () => {
    if (!file) {
      console.log("no file");
      return <Typography>No file</Typography>;
    }

    if (library.length === 0) {
      console.log("no library");
      return <Typography>No library</Typography>;
    }

    console.log({ file, mode, db: library });
    // saveUpload({
    //   file,
    //   mode,
    //   db: library,
    // });
  };

  if (isPending) {
    return <Typography>...Loading</Typography>;
  }

  if (error) {
    return <Typography>Error occured</Typography>;
  }

  return (
    <Modal open={open} onClose={handleClose}>
      <Box sx={style}>
        <FormControlLabel
          control={
            <Checkbox
              defaultChecked
              value={mode === "create"}
              onChange={(event) => handleCheck(event.target.checked)}
            />
          }
          label="New Library?"
        />
        <Autocomplete
          options={libraries}
          onChange={(_event, newValue) => handleLibraryChange(newValue)}
          value={library}
          freeSolo
          renderInput={(params) => <TextField {...params} label="Library" />}
        />
        <Button
          component="label"
          role={undefined}
          variant="contained"
          tabIndex={-1}
          startIcon={<CloudUpload />}
        >
          Upload .Zip
          <VisuallyHiddenInput
            type="file"
            onChange={(event) => handleUpload(event.target.files)}
          />
        </Button>

        <Button onClick={handleSave}>Save</Button>
        <Button>Cancel</Button>
      </Box>
    </Modal>
  );
};

export default UploadModal;
