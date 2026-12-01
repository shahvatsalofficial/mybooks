export const invoiceKeys = {
  all: ["invoices"] as const,
  list: (status: string, page: number) =>
    [...invoiceKeys.all, "list", { status, page }] as const,
  detail: (id: string) => [...invoiceKeys.all, "detail", id] as const,
};
