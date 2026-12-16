const IGNORED_SENDERS = [/^bot@/i, /^noreply@/i, /^mailer-daemon@/i];

export function shouldProcessInbound(sender, threadRepliesLastHour) {
  if (IGNORED_SENDERS.some((rx) => rx.test(sender))) {
    return { allowed: false, reason: 'IGNORED_AUTOMATED_SENDER' };
  }
  if (threadRepliesLastHour >= 3) {
    return { allowed: false, reason: 'THREAD_HOURLY_CAP_REACHED' };
  }
  return { allowed: true };
}
