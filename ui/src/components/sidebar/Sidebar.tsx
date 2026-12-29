import { Box, Drawer, Typography } from "@mui/material";
import AccordionList from "./AccordianList";
import { useEffect, useState } from "react";
import { useGetLibraries } from "../../hook/useGetLibraries";
import { useAlert } from "../../hook/useAlert";

const Sidebar = () => {
  const { data: libraries = [], isPending, error } = useGetLibraries();

  const {setAlert} = useAlert()

  const drawerWidth = 240;

  const [expandedAccordion, setExpandedAccordion] = useState<null | string>(
    null,
  );

  const handleExpandedChange = (newValue: string) => {
    setExpandedAccordion(newValue === expandedAccordion ? null : newValue);
  };


  useEffect(() => {
    if (error) setAlert(error.message, "error");
  }, [error, setAlert]);

  return (
    <Drawer
      variant="permanent"
      sx={{
        width: drawerWidth,
        flexShrink: 0,
        height: "100%",
        "& .MuiDrawer-paper": {
          width: drawerWidth,
          boxSizing: "border-box",
          position: "relative",
          height: "100%",
          overflow: "auto",
        },
      }}
    >
      <Box sx={{ gap: 2, display: "flex", flexDirection: "column" }}>
        {isPending ? (
          <Typography>Loading....</Typography>
        ) : (
          libraries.map((lib: string) => (
            <AccordionList
              key={lib}
              db={lib}
              expandedAccordion={expandedAccordion}
              handleExpandedChange={handleExpandedChange}
            />
          ))
        )}
      </Box>
    </Drawer>
  );
};

export default Sidebar;
