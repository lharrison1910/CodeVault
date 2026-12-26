import { useState } from "react";
import { useGetDocument } from "../hook/useGetDocument";
import { RenderContext } from "./render.context";
import { type ProviderProps } from "./ProviderProps";
import { useAlert } from "../hook/useAlert";

export function RenderProvider({ children }: ProviderProps) {
  const [selectedDoc, setSelectedDoc] = useState<number>();
  const [selectedLib, setSelectedLib] = useState<string>();
  const { data: document, error } = useGetDocument(
    selectedLib ?? "",
    selectedDoc ?? 0,
  );

  const {setAlert} = useAlert()

  if(error){
    setAlert(error.message, "error")
  }

  const handleChange = (newLib: string, newDoc: number) => {
    setSelectedLib(newLib);
    setSelectedDoc(newDoc);
  };

  return (
    <RenderContext.Provider value={{ document: document ?? "", handleChange }}>
      {children}
    </RenderContext.Provider>
  );
}
