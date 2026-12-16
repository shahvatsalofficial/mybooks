curl -s -o /dev/null -w "%{http_code}\n" -X POST http://localhost:3000/api/items -H "Content-Type: application/json" -d '{"title":"Q1 Retainer","monthlyValueCents":250000}'
