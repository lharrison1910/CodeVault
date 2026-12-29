import { AppBar, Autocomplete, Button, TextField, Typography } from "@mui/material"
import UploadModal from "../UploadModal/UploadModal"
import { useEffect, useState } from "react"
import { useSearchDocuments, type SearchResult } from "../../hook/useSearchDocuments"
import { useRender } from "../../hook/useRender"

const Navbar = () => {
    const [open, setOpen] = useState(false)
    const [inputValue, setInputValue] = useState("")
    const [debouncedQuery, setDebouncedQuery] = useState("")
    const { handleChange } = useRender()
    const { data: results = [], isFetching } = useSearchDocuments(debouncedQuery)

    useEffect(() => {
        const timer = setTimeout(() => setDebouncedQuery(inputValue), 300)
        return () => clearTimeout(timer)
    }, [inputValue])

    return (<>
        <AppBar position="static" sx={{ gridColumn: '1 / -1', display: "flex", flexDirection: 'row', p: 1, justifyContent: 'space-between' }}>
            <Autocomplete<SearchResult>
                options={results}
                value={null}
                loading={isFetching}
                getOptionLabel={(option) => option.title}
                isOptionEqualToValue={(option, value) => option.id === value.id && option.library === value.library}
                filterOptions={(x) => x}
                inputValue={inputValue}
                noOptionsText={inputValue.trim().length < 2 ? "Type to search..." : "No results found"}
                onInputChange={(_, value, reason) => {
                    if (reason !== "reset") setInputValue(value)
                }}
                onChange={(_, value) => {
                    if (value) {
                        handleChange(value.library, value.id)
                        setInputValue("")
                    }
                }}
                renderOption={(props, option) => (
                    <li {...props} key={`${option.library}-${option.id}`}>
                        <div>
                            <Typography variant="body2">{option.title}</Typography>
                            <Typography variant="caption" color="text.secondary">{option.library}</Typography>
                        </div>
                    </li>
                )}
                renderInput={(params) => (
                    <TextField {...params} placeholder="Search documents..." size="small" />
                )}
                sx={{ width: '45%' }}
            />
            <Button onClick={() => setOpen(!open)}>Upload .Zip</Button>
        </AppBar>
        <UploadModal open={open} handleClose={() => setOpen(!open)} />
    </>)
}

export default Navbar
