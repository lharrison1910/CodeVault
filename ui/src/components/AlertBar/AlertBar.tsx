import { Alert, type AlertColor } from "@mui/material";
import { useAlert } from "../../hook/useAlert";

const AlertBar = () => {
  const { message, severity, setAlert } = useAlert();

  const handleClose = () => {
    setAlert(null, null);
  };

  if (!message) {
    return null;
  }

  return (
    <Alert
      severity={(severity as AlertColor | undefined) ?? "info"}
      onClose={handleClose}
    >
      {message}
    </Alert>
  );
};

export default AlertBar;
