import { useState } from "react";

export function MainRenderProvider(){
    const [selectedDoc, setSelectedDoc] = useState<number>()

    const handleSelectedDocChange = (newValue: number) => {
        setSelectedDoc(newValue)
    }
}