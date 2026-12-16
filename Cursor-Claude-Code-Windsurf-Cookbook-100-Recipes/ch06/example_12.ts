it("recovers when user clicks retry after a transient 500 error", async () => {
  let attempt = 0;
  server.use(
    http.get("*/v1/ledger/entries", () => {
      attempt += 1;
      if (attempt === 1) {
        return HttpResponse.json({ title: "Internal Error", status: 500 }, { status: 500 });
      }
      return HttpResponse.json({
        items: [{ id: "ent_99", amount_cents: 2500, created_at: "2026-12-07T12:00:00Z" }],
        next_cursor: null,
        has_more: false,
      });
    })
  );

  const user = userEvent.setup();
  render(<LedgerTable tenantId="acme_corp" />);
  expect(await screen.findByRole("alert")).toHaveTextContent("Internal Error");

  await user.click(screen.getByRole("button", { name: /retry/i }));
  expect(await screen.findByText("ent_99")).toBeInTheDocument();
});
