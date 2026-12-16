// src/lib/qualify-lead.ts
import { z } from "zod";

export const LeadScoreSchema = z.object({
  intent: z.enum(["high", "medium", "low"]),
  budgetTier: z.enum(["enterprise", "growth", "starter", "unknown"]),
  score: z.number().int().min(0).max(100),
  needsHumanHandoff: z.boolean(),
  nextReply: z.string().min(5).max(320),
});

export type LeadScore = z.infer<typeof LeadScoreSchema>;

export function routeQualifiedLead(lead: LeadScore) {
  if (lead.score >= 75 || lead.needsHumanHandoff) {
    return { action: "notify_sales_rep", crmStage: "SQL_HOT" };
  }
  return { action: "send_automated_reply", crmStage: "MQL_NURTURE" };
}
