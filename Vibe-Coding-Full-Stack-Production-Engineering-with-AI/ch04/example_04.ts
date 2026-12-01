import type { FastifyInstance } from "fastify";
import { z } from "zod";

const Body = z.object({ customerId: z.string().uuid(), amountCents: z.number().int().positive() });
export function registerInvoiceRoutes(app: FastifyInstance, svc: { create: Function }) {
  app.post("/v1/invoices", async (req, reply) => {
    const parsed = Body.safeParse(req.body);
    if (!parsed.success) {
      return reply.code(422).type("application/problem+json").send({
        type: "urn:err:validation", title: "Invalid", status: 422, detail: parsed.error.issues[0].message,
      });
    }
    return reply.code(201).send(await svc.create(parsed.data));
  });
}
