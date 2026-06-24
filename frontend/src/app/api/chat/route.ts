import { NextRequest, NextResponse } from "next/server";

const MOCK_REPLIES = [
  "That's a really meaningful thing to share. Let's explore that together — what feels most heavy about it right now?",
  "I hear you. It sounds like you're carrying a lot. What's one small step that might make today feel a little lighter?",
  "That takes courage to acknowledge. What does success look like for you in this situation?",
  "You're not alone in feeling that way. What has helped you get through similar moments in the past?",
  "Let's slow down for a second. Take a breath. What's the most important thing you need right now?",
];

/**
 * Mock chat endpoint used when NEXT_PUBLIC_API_URL is empty (local UI testing).
 *
 * Returns a canned supportive response after a short simulated delay so the
 * frontend loading state and message flow can be exercised without a real
 * OpenAI API key or a running FastAPI backend.
 */
export async function POST(req: NextRequest) {
  const body = (await req.json()) as { message?: string };

  if (!body.message?.trim()) {
    return NextResponse.json({ detail: "message is required" }, { status: 400 });
  }

  // Simulate network latency so the loading indicator is visible during testing.
  await new Promise((resolve) => setTimeout(resolve, 800));

  const reply = MOCK_REPLIES[Math.floor(Math.random() * MOCK_REPLIES.length)];
  return NextResponse.json({ reply });
}
