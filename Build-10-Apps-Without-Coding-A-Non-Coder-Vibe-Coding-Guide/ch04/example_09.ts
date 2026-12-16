export function routeQualifiedLead(lead: LeadScore) {
  if (lead.score >= 75 || lead.needsHumanHandoff || lead.budgetTier === "enterprise") {
    return { action: "notify_sales_rep", crmStage: "SQL_HOT" };
  }
  return { action: "send_automated_reply", crmStage: "MQL_NURTURE" };
}
