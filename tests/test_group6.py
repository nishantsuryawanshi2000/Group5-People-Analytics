
import httpx

from app.ingestion.group6 import Group6Client



def mock_group6_api(request):
    if request.url.path == "/api/catalogue":
        return httpx.Response(
            200,
            json={
                "categories": [
                    {
                        "id": "category-1",
                        "name": "Development",
                        "roles": [
                            {"id": "role-1", "name": "Backend Developer"}
                        ],
                    }
                ],
                "seniority_levels": [
                    {"code": "JUNIOR", "label": "Junior"},
                    {"code": "SENIOR", "label": "Senior"},
                    {"code": "EXPERT", "label": "Expert"},
                ],
            },
        )

    if request.url.path == "/api/seniority-levels":
        return httpx.Response(
            200,
            json=[{"code": "SENIOR", "label": "Senior"}],
        )

    if request.url.path == "/api/suppliers":
        return httpx.Response(
            200,
            json=[
                {
                    "id": "sup-01",
                    "name": "TechCorp",
                    "active": True,
                    "selectable": True,
                }
            ],
        )

    if request.url.path == "/api/framework-contracts":
        return httpx.Response(
            200,
            json=[
                {
                    "id": "contract-1",
                    "supplier_id": "sup-01",
                    "reference": "fc-2027",
                    "status": "ACTIVE",
                }
            ],
        )

    if request.url.path == "/api/framework-contracts/contract-1/versions":
        return httpx.Response(
            200,
            json=[
                {
                    "id": "version-1",
                    "version_number": 1,
                    "status": "ACTIVE",
                    "travel_surcharge_cap": 60.0,
                    "rates": [],
                }
            ],
        )

    if request.url.path == "/api/contract-versions/version-1/rates":
        return httpx.Response(
            200,
            json=[
                {
                    "role_id": "role-1",
                    "role_name": "Backend Developer",
                    "seniority": "SENIOR",
                    "max_daily_rate": 850.0,
                    "currency": "EUR",
                }
            ],
        )

    return httpx.Response(404, json={"detail": "Not found"})



def test_get_catalogue():
    transport = httpx.MockTransport(mock_group6_api)

    with Group6Client(transport=transport) as client:
        result = client.get_catalogue()

    assert result["categories"][0]["name"] == "Development"
    assert result["categories"][0]["roles"][0]["name"] == "Backend Developer"


def test_get_seniority_levels():
    transport = httpx.MockTransport(mock_group6_api)

    with Group6Client(transport=transport) as client:
        result = client.get_seniority_levels()

    assert result[0]["code"] == "SENIOR"


def test_api_error_is_raised():
    transport = httpx.MockTransport(mock_group6_api)

    with Group6Client(transport=transport) as client:
        try:
            client.client.get("/api/unknown").raise_for_status()
            assert False, "Expected HTTPStatusError"
        except httpx.HTTPStatusError as error:
            assert error.response.status_code == 404

def test_get_suppliers():
    transport = httpx.MockTransport(mock_group6_api)

    with Group6Client(transport=transport) as client:
        result = client.get_suppliers()

    assert result[0]["id"] == "sup-01"
    assert result[0]["selectable"] is True


def test_get_framework_contracts():
    transport = httpx.MockTransport(mock_group6_api)

    with Group6Client(transport=transport) as client:
        result = client.get_framework_contracts()

    assert result[0]["reference"] == "fc-2027"
    assert result[0]["status"] == "ACTIVE"


def test_get_contract_versions():
    transport = httpx.MockTransport(mock_group6_api)

    with Group6Client(transport=transport) as client:
        result = client.get_contract_versions("contract-1")

    assert result[0]["version_number"] == 1
    assert result[0]["status"] == "ACTIVE"


def test_get_contract_rates():
    transport = httpx.MockTransport(mock_group6_api)

    with Group6Client(transport=transport) as client:
        result = client.get_contract_rates("version-1")

    assert result[0]["max_daily_rate"] == 850.0
    assert result[0]["currency"] == "EUR"
