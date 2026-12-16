if (nextState === 'REJECTED' && (!reason || reason.trim().length < 10)) {
  throw new Error('REJECTION_REASON_REQUIRED');
}
