import { useState } from "react";
import { type ProviderProps } from "../ProviderProps";
import { AlertContext } from "./alert.context";

export function AlertProvider({ children }: ProviderProps) {
  const [message, setMessage] = useState<string | null>(null);
  const [severity, setSeverity] = useState<string | null>(null);

  const setAlert = (message: string | null, severity: string | null) => {
    setMessage(message);
    setSeverity(severity);
  };

  return (
    <AlertContext.Provider value={{ message, severity, setAlert }}>
      {children}
    </AlertContext.Provider>
  );
}
