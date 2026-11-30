export interface ApiError { readonly code: string; readonly message: string; }

export async function postTask(payload: InvoiceItem): Promise<InvoiceItem> {
  const res = await fetch("/api/tasks", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(payload),
  });
  if (!res.ok) {
    const err = (await res.json()) as ApiError;
    throw new Error(`${err.code}: ${err.message}`);
  }
  return (await res.json()) as InvoiceItem;
}
