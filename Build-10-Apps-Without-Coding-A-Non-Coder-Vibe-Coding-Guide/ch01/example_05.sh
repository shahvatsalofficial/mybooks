curl -s -X POST http://localhost:3000/api/waitlist -H "Content-Type: application/json" -d '{"email":"alex@example.com","useCase":"Automate weekly client reports"}'
curl -s -X POST http://localhost:3000/api/waitlist -H "Content-Type: application/json" -d '{"email":"not-an-email","useCase":"hi"}'
