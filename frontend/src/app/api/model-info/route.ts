import { NextResponse } from "next/server";
import { getModelInfo } from "@/services/api";

export async function GET() {
  try {
    return NextResponse.json(await getModelInfo(), { status: 200 });
  } catch (error) {
    return NextResponse.json(error, { status: 503 });
  }
}
