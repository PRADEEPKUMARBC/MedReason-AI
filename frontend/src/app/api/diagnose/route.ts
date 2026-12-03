import { NextRequest, NextResponse } from "next/server";
import { submitDiagnosis } from "@/services/api";

export async function POST(request: NextRequest) {
  try {
    const payload = await request.json();
    return NextResponse.json(await submitDiagnosis(payload), { status: 200 });
  } catch (error) {
    if (error && typeof error === "object" && "status" in error) {
      const apiError = error as { status: number };
      return NextResponse.json(error, { status: apiError.status || 503 });
    }
    return NextResponse.json(
      { status: 503, message: "The backend request could not be completed." },
      { status: 503 },
    );
  }
}
