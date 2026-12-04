import { NextResponse } from "next/server";
import { submitAgentChat } from "@/services/api";

export async function POST(request: Request) {
  try {
    const payload = await request.json();
    return NextResponse.json(await submitAgentChat(payload), { status: 200 });
  } catch (error) {
    if (error && typeof error === "object" && "status" in error) {
      const apiError = error as { status: number };
      return NextResponse.json(error, { status: apiError.status || 503 });
    }
    return NextResponse.json(
      { status: 503, message: "The healthcare agent could not be reached." },
      { status: 503 },
    );
  }
}
