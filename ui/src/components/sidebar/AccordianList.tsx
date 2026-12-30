import {
  Accordion,
  AccordionDetails,
  AccordionSummary,
  Button,
  Typography,
} from "@mui/material";
import { useEffect } from "react";
import { useGetDocuments } from "../../hook/useGetDocuments";
import { useRender } from "../../hook/useRender";
import { useAlert } from "../../hook/useAlert";

interface DocumentItem {
  id: number;
  title: string;
}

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
  const { setAlert } = useAlert();

  const handleClick = (newDoc: number) => {
    handleChange(db, newDoc);
  };

  useEffect(() => {
    if (error) setAlert(error.message, "error");
  }, [error, setAlert]);

  if (isPending) {
    return <Typography>Loading ...</Typography>;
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
        {documents.map((doc: DocumentItem) => (
          <Button key={doc.id} onClick={() => handleClick(doc.id)}>
            {doc.title}
          </Button>
        ))}
      </AccordionDetails>
    </Accordion>
  );
};

export default AccordionList;
