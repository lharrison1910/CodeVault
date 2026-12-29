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
import { useEffect, useRef, useState } from "react";
import { useGetLibraries } from "../../hook/useGetLibraries";
import { useAlert } from "../../hook/useAlert";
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

const UploadModal = ({ open, handleClose }: { open: boolean; handleClose: () => void }) => {
    const { data: libraries = [], error: librariesError } = useGetLibraries();
    const { setAlert } = useAlert();
    const { mutate, isPending } = useUploadDocuments();
    const fileInputRef = useRef<HTMLInputElement>(null);

    const [isNewLibrary, setIsNewLibrary] = useState(true);
    const [libraryName, setLibraryName] = useState("");
    const [selectedFile, setSelectedFile] = useState<File | null>(null);
    const [isDragOver, setIsDragOver] = useState(false);

    useEffect(() => {
        if (librariesError) setAlert(librariesError.message, "error");
    }, [librariesError, setAlert]);

    const acceptFile = (file: File) => {
        if (!file.name.toLowerCase().endsWith(".zip")) {
            setAlert("Only .zip files are accepted", "error");
            return;
        }
        setSelectedFile(file);
    };

    const handleDragOver = (e: React.DragEvent) => {
        e.preventDefault();
        setIsDragOver(true);
    };

    const handleDragLeave = (e: React.DragEvent) => {
        e.preventDefault();
        setIsDragOver(false);
    };

    const handleDrop = (e: React.DragEvent) => {
        e.preventDefault();
        setIsDragOver(false);
        const file = e.dataTransfer.files[0];
        if (file) acceptFile(file);
    };

    const handleSave = () => {
        if (!selectedFile || !libraryName) return;
        mutate(
            { file: selectedFile, mode: isNewLibrary ? "create" : "existing", db: libraryName },
            { onSuccess: handleClose }
        );
    };

    const handleCancel = () => {
        setSelectedFile(null);
        setLibraryName("");
        setIsNewLibrary(true);
        handleClose();
    };

    const canSave = !!selectedFile && !!libraryName && !isPending;

    return (
        <Modal open={open} onClose={handleCancel}>
            <Box sx={style}>
                <FormControlLabel
                    control={
                        <Checkbox
                            checked={isNewLibrary}
                            onChange={(e) => {
                                setIsNewLibrary(e.target.checked);
                                setLibraryName("");
                            }}
                        />
                    }
                    label="New Library?"
                />

                {isNewLibrary ? (
                    <TextField
                        label="Library name"
                        value={libraryName}
                        onChange={(e) => setLibraryName(e.target.value)}
                    />
                ) : (
                    <Autocomplete
                        options={libraries}
                        value={libraryName || null}
                        onChange={(_e, value) => setLibraryName(value ?? "")}
                        renderInput={(params) => <TextField {...params} label="Library" />}
                    />
                )}

                <Box
                    onDragOver={handleDragOver}
                    onDragEnter={handleDragOver}
                    onDragLeave={handleDragLeave}
                    onDrop={handleDrop}
                    onClick={() => fileInputRef.current?.click()}
                    sx={{
                        border: "2px dashed",
                        borderColor: isDragOver ? "primary.main" : selectedFile ? "success.main" : "divider",
                        borderRadius: 1,
                        p: 3,
                        display: "flex",
                        flexDirection: "column",
                        alignItems: "center",
                        gap: 1,
                        cursor: "pointer",
                        bgcolor: isDragOver ? "action.hover" : "transparent",
                        transition: "border-color 0.15s, background-color 0.15s",
                        "&:hover": { bgcolor: "action.hover" },
                    }}
                >
                    <CloudUpload sx={{ fontSize: 36, color: isDragOver ? "primary.main" : "text.secondary" }} />
                    {selectedFile ? (
                        <Typography variant="body2" sx={{ fontWeight: 500, textAlign: "center" }}>
                            {selectedFile.name}
                        </Typography>
                    ) : (
                        <>
                            <Typography variant="body2" sx={{ textAlign: "center" }}>
                                Drag & drop a <strong>.zip</strong> file here
                            </Typography>
                            <Typography variant="caption" color="text.secondary">
                                or click to browse
                            </Typography>
                        </>
                    )}
                    <VisuallyHiddenInput
                        ref={fileInputRef}
                        type="file"
                        accept=".zip"
                        onChange={(e) => {
                            const file = e.target.files?.[0];
                            if (file) acceptFile(file);
                        }}
                    />
                </Box>

                <Button variant="contained" onClick={handleSave} disabled={!canSave}>
                    {isPending ? "Uploading…" : "Save"}
                </Button>
                <Button onClick={handleCancel} disabled={isPending}>
                    Cancel
                </Button>
            </Box>
        </Modal>
    );
};

export default UploadModal;
