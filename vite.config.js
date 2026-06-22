import { defineConfig } from "vite";
import react from "@vitejs/plugin-react";

export default defineConfig({
  plugins: [react()],
  base: "/build-a-high-end-modern-fintech-banking-dashboard-inspired-by-mercury-the-ui-should-feature-a-sleek/",
  build: { outDir: "dist", assetsDir: "assets" },
  server: { port: 3000 },
});
