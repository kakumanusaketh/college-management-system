import axios from "axios";

/**
 * Axios client for the CMS Flask API.
 *
 * - Dev / local preview: default base `/api` → Vite proxies to http://127.0.0.1:5000
 *   (see vite.config.js). Start backend: `python app.py` from `backend/`.
 * - Production: set VITE_API_BASE to the public API origin (e.g. https://api.example.com)
 *   or the same origin if your host reverse-proxies /api to Flask.
 */
const baseURL =
  import.meta.env.VITE_API_BASE != null && import.meta.env.VITE_API_BASE !== ""
    ? import.meta.env.VITE_API_BASE
    : "/api";

const api = axios.create({
  baseURL,
  headers: { "Content-Type": "application/json" },
});

export default api;
