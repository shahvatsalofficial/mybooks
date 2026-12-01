import { z } from "zod";

export const InvoiceInputSchema = z.object({
  customerId: z.string().uuid(),
  amountCents: z.number().int().positive().max(10_000_000),
  currency: z.enum(["USD", "INR", "EUR"]),
});
export type InvoiceInput = z.infer<typeof InvoiceInputSchema>;

export function validateBeforeOptimisticCache(raw: unknown): InvoiceInput {
  const parsed = InvoiceInputSchema.safeParse(raw);
  if (!parsed.success) throw new Error(parsed.error.issues[0].message);
  return parsed.data;
}
