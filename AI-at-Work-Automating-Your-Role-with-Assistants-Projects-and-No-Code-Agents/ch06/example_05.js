if (typeof current?.tickets !== 'number' || typeof previous?.tickets !== 'number' || previous.tickets <= 0) {
  throw new Error('Invalid metric row: missing or non-positive numeric tickets count');
}
