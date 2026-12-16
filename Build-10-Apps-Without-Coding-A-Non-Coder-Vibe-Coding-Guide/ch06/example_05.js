export function guardImpersonationWrite(session, method) {
  if (session.impersonating && ['POST', 'PUT', 'PATCH', 'DELETE'].includes(method)) {
    return {
      allowed: false,
      status: 403,
      error: 'READ_ONLY_IMPERSONATION: Mutations disabled during support view.',
    };
  }
  return { allowed: true };
}
