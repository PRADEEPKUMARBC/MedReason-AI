import { NextResponse } from "next/server";
import { getHealth } from "@/services/api";

export async function GET() {
  try {
    return NextResponse.json(await getHealth(), { status: 200 });
  } catch (error) {
    return NextResponse.json(error, { status: 503 });
  }
}
