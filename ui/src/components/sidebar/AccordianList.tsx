import {
  Accordion,
  AccordionDetails,
  AccordionSummary,
  Button,
  Typography,
} from "@mui/material";
import { useGetDocuments } from "../../hook/useGetDocuments";
import { useGetDocument } from "../../hook/useGetDocument";
import { useState } from "react";
import { RenderProvider } from "../../context/render.provider";
import { useRender } from "../../hook/useRender";

interface AccordionProps {
  db: string;
  expandedAccordion: string | null;
  handleExpandedChange: (newValue: string) => void;
}

const AccordionList = ({
  db,
  expandedAccordion,
  handleExpandedChange,
}: AccordionProps) => {
  const { data: documents = [], isPending, error } = useGetDocuments(db);
  const { handleChange } = useRender();

  const handleClick = (newDoc: number) => {
    handleChange(db, newDoc);
  };

  if (isPending) {
    return <Typography>Loading ...</Typography>;
  }

  if (error) {
    return <Typography>Error has occured: {error.message}</Typography>;
  }

  return (
    <Accordion
      expanded={expandedAccordion === db}
      onChange={() => handleExpandedChange(db)}
    >
      <AccordionSummary>
        <Typography component="span">{db}</Typography>
      </AccordionSummary>
      <AccordionDetails>
        {documents.map((doc) => (
          <Button key={doc.id} onClick={() => handleClick(doc.id)}>
            {doc.title}
          </Button>
        ))}
      </AccordionDetails>
    </Accordion>
  );
};

export default AccordionList;
