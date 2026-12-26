import { createContext } from "react";

export interface AlertContextProps {
  message: string | null;
  severity: string | null;
  setAlert: (message: string | null, severity: string | null) => void;
}

export const AlertContext = createContext<AlertContextProps>({
  message: null,
  severity: null,
  setAlert: (_message, _severity) => {},
});
