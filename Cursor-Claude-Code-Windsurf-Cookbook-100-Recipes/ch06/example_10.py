import schemathesis
from hypothesis import settings
from app.main import app

schema = schemathesis.from_asgi("/openapi.json", app=app)


@schema.parametrize()
@settings(max_examples=25)
def test_api_conforms_to_openapi_contract(case):
    response = case.call_asgi(
        headers={"Authorization": "Bearer pl_test_contract_key"}
    )
    case.validate_response(response)
