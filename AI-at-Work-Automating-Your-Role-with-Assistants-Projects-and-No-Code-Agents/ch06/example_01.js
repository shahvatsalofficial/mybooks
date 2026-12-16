const rows = $input.all().map(i => i.json);
const current = rows[rows.length - 1];
const previous = rows[rows.length - 2];

const ticketDelta = ((current.tickets - previous.tickets) / previous.tickets * 100).toFixed(1);
const slaDelta = (current.sla_pct - previous.sla_pct).toFixed(1);

return [{
  json: {
    week_ending: current.week_ending,
    tickets_total: current.tickets,
    tickets_wow_pct: `${ticketDelta > 0 ? '+' : ''}${ticketDelta}%`,
    sla_pct: current.sla_pct,
    sla_wow_pts: `${slaDelta > 0 ? '+' : ''}${slaDelta} pts`,
    sev1_count: current.sev1_count,
    top_blocker: current.top_blocker
  }
}];
