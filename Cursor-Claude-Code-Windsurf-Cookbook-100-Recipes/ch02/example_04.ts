import NextAuth, { type DefaultSession } from 'next-auth';
import GitHub from 'next-auth/providers/github';

declare module 'next-auth' {
  interface Session {
    user: DefaultSession['user'] & { id: string; tenantId: string; role: 'OWNER' | 'ADMIN' | 'VIEWER' };
  }
}

export const { handlers, auth, signIn, signOut } = NextAuth({
  providers: [GitHub],
  session: { strategy: 'jwt', maxAge: 60 * 60 * 8 },
  callbacks: {
    jwt({ token, user }) {
      if (user) {
        token.tenantId = (user as { tenantId?: string }).tenantId ?? 'pending';
        token.role = (user as { role?: 'OWNER' | 'ADMIN' | 'VIEWER' }).role ?? 'VIEWER';
      }
      return token;
    },
    session({ session, token }) {
      session.user.id = token.sub ?? '';
      session.user.tenantId = String(token.tenantId);
      session.user.role = token.role as 'OWNER' | 'ADMIN' | 'VIEWER';
      return session;
    },
  },
});
