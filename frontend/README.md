# Mental Coach AI — Frontend

A Next.js chat interface for the FastAPI mental coach backend.

## Prerequisites

- Node.js 18+ (install via [nvm](https://github.com/nvm-sh/nvm): `nvm install 22 && nvm use 22`)
- The FastAPI backend running on `http://localhost:8000` (see `api/README.md`)

## Local Development

```bash
# From the frontend/ directory
npm install
npm run dev
```

Open [http://localhost:3000](http://localhost:3000) in your browser.

The frontend reads `NEXT_PUBLIC_API_URL` from `.env.local` (already set to `http://localhost:8000`).
Make sure the FastAPI backend is running before you send messages.

## Production Build

```bash
npm run build
npm start
```

## Deployment (Vercel)

The `vercel.json` at the repo root configures both the Next.js frontend and the FastAPI backend
as separate Vercel builds. Run `vercel` from the repo root — no extra configuration is needed.

Set the `OPENAI_API_KEY` environment variable in your Vercel project settings.