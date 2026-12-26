import { useContext } from "react";
import { AlertContext } from "../context/AlertContext/alert.context";

export const useAlert = () => useContext(AlertContext);
