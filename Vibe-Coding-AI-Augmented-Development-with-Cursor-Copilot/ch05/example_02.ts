export interface InvoiceItem {
  readonly id: string;
  readonly amount_cents: number;
  readonly note?: string;
}
