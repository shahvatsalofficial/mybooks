// apps/web/src/test/mswHandlers.ts
import { http, HttpResponse } from "msw";
import { setupServer } from "msw/node";

export const handlers = [
  http.get("*/v1/ledger/entries", ({ request }) => {
    const url = new URL(request.url);
    const cursor = url.searchParams.get("cursor");
    if (cursor === "page_2") {
      return HttpResponse.json({
        items: [{ id: "ent_03", amount_cents: 1200, created_at: "2026-12-07T10:00:00Z" }],
        next_cursor: null,
        has_more: false,
      });
    }
    return HttpResponse.json({
      items: [
        { id: "ent_01", amount_cents: 4900, created_at: "2026-12-07T12:00:00Z" },
        { id: "ent_02", amount_cents: 8500, created_at: "2026-12-07T11:00:00Z" },
      ],
      next_cursor: "page_2",
      has_more: true,
    });
  }),
];

export const server = setupServer(...handlers);
