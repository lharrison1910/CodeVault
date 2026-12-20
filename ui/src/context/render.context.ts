import { createContext } from "react";

export interface RenderContextProps {
  document: string;
  handleChange: (newLib: string, newDoc: number) => void;
}

export const RenderContext = createContext<RenderContextProps>({
  document: "",
  handleChange: (_newLib: string, _newDoc: number) => {},
});
