import { NextResponse } from 'next/server';
import type { NextRequest } from 'next/server';

export function middleware(request: NextRequest) {
  // Simple check for token cookie or just use Dashboard state check for Phase-II
  // For a robust implementation, we would check the session here.
  // In Phase-II, we rely on the Dashboard component's internal check and
  // API 401 responses for enforcement.
  return NextResponse.next();
}

export const config = {
  matcher: ['/dashboard/:path*'],
};
