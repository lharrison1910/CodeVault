import { useState } from "react";
import { useGetDocument } from "../hook/useGetDocument";
import { RenderContext } from "./render.context";
import { type ProviderProps } from "./ProviderProps";

export function RenderProvider({ children }: ProviderProps) {
  const [selectedDoc, setSelectedDoc] = useState<number>();
  const [selectedLib, setSelectedLib] = useState<string>();
  const { data: document } = useGetDocument(
    selectedLib ?? "",
    selectedDoc ?? 0,
  );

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
