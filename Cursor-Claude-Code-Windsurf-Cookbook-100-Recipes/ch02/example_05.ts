import { NextResponse } from 'next/server';
import { auth } from '@/auth';

export default auth((req) => {
  const isProtected = req.nextUrl.pathname.startsWith('/dashboard');
  if (isProtected && !req.auth) {
    return NextResponse.redirect(new URL('/login', req.url));
  }
  const res = NextResponse.next();
  res.headers.set('x-request-id', crypto.randomUUID());
  return res;
});

export const config = {
  matcher: ['/dashboard/:path*', '/api/v1/:path*'],
};
