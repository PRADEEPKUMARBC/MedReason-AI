import { NextResponse } from "next/server";
import { getAgentHealth } from "@/services/api";

export async function GET() {
  try {
    return NextResponse.json(await getAgentHealth(), { status: 200 });
  } catch (error) {
    return NextResponse.json(error, { status: 503 });
  }
}
