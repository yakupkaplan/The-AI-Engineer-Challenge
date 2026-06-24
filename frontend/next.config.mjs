/** @type {import('next').NextConfig} */
const nextConfig = {
  // When deployed on Vercel alongside the Python backend, rewrite /api/* to the same origin.
  // For local dev the NEXT_PUBLIC_API_URL env var points at http://localhost:8000.
};

export default nextConfig;
