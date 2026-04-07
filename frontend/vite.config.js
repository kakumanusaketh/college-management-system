import { defineConfig } from "vite";
import react from "@vitejs/plugin-react";

/**
 * Proxy /api/* → Flask on port 5000 (path rewrite drops the /api prefix).
 * Used for `vite` (dev) and `vite preview` so the SPA can call `/api/login`, etc.
 */
const apiProxy = {
  "/api": {
    target: "http://127.0.0.1:5000",
    changeOrigin: true,
    rewrite: (path) => path.replace(/^\/api/, ""),
  },
};

export default defineConfig({
  plugins: [react()],
  server: {
    proxy: apiProxy,
  },
  preview: {
    proxy: apiProxy,
  },
});
