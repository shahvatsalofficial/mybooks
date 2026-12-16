const ALLOWED = {
  DRAFT: ['PENDING'],
  PENDING: ['APPROVED', 'REJECTED'],
  APPROVED: ['PAID'],
};

export function assertTransition(item, nextState, actor, reason = '') {
  if (!ALLOWED[item.status]?.includes(nextState)) {
    throw new Error(`INVALID_TRANSITION: ${item.status} -> ${nextState}`);
  }
  if (nextState === 'APPROVED' && actor.id === item.submitterId) {
    throw new Error('SELF_APPROVAL_FORBIDDEN');
  }
  if (nextState === 'APPROVED' && actor.role === 'Manager' && item.amountCents > 250000) {
    throw new Error('AMOUNT_EXCEEDS_MANAGER_LIMIT');
  }
  if (nextState === 'REJECTED' && reason.trim().length < 10) {
    throw new Error('REJECTION_REASON_REQUIRED');
  }
}
