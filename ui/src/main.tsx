import { StrictMode } from "react";
import { createRoot } from "react-dom/client";
import "./index.css";
import App from "./App.tsx";
import Sidebar from "./components/sidebar/Sidebar.tsx";
import Navbar from "./components/navbar/Navbar.tsx";
import { QueryClient, QueryClientProvider } from "@tanstack/react-query";
import { RenderProvider } from "./context/render.provider.tsx";
import AlertBar from "./components/AlertBar/AlertBar.tsx";
import { AlertProvider } from "./context/AlertContext/alert.provider.tsx";

const queryClient = new QueryClient({
  defaultOptions: {
    queries: {
      staleTime: 30_000,
      gcTime: 5 * 60_000,
      refetchOnWindowFocus: true,
    },
  },
});

createRoot(document.getElementById("root")!).render(
  <StrictMode>
    <QueryClientProvider client={queryClient}>
      <RenderProvider>
        <AlertProvider>
          <div className="wrapper">
            <Navbar />
            <Sidebar />
            <div className="main-content">
              <AlertBar />
              <App />
            </div>
          </div>
        </AlertProvider>
      </RenderProvider>
    </QueryClientProvider>
  </StrictMode>,
);
