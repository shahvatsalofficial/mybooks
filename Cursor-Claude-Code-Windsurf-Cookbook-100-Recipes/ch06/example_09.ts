describe("PulseLedger Dashboard E2E", () => {
  beforeEach(() => {
    cy.request("POST", `${Cypress.env("API_URL")}/internal/test/seed`, {
      tenant_id: "cy_acme_01",
      entry_count: 60,
    }).then((res) => {
      expect(res.status).to.eq(201);
      cy.setCookie("pulse_session", res.body.session_token);
    });
  });

  it("paginates ledger entries via cursor and triggers CSV export", () => {
    cy.intercept("GET", "**/v1/ledger/entries*").as("getEntries");
    cy.intercept("POST", "**/v1/exports/presign*").as("presignExport");

    cy.visit("/dashboard");
    cy.wait("@getEntries").its("response.statusCode").should("eq", 200);

    cy.get('[data-testid="ledger-row"]').should("have.length", 50);
    cy.get('[data-testid="load-more-btn"]').click();
    cy.wait("@getEntries");
    cy.get('[data-testid="ledger-row"]').should("have.length", 60);

    cy.get('[data-testid="export-csv-btn"]').click();
    cy.wait("@presignExport").its("response.body.export_id").should("be.a", "string");
  });
});
