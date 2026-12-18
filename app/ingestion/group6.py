
import os

import httpx
from dotenv import load_dotenv


load_dotenv()


class Group6Client:
    """Read data from the Group 6 External Recruiting API."""

    def __init__(self, transport=None):
        self.base_url = os.getenv(
            "GROUP6_API_BASE_URL",
            "http://localhost:8000"
        ).rstrip("/")

        self.client = httpx.Client(
            base_url=self.base_url,
            timeout=10.0,
            transport=transport,
            headers={
                # Development stand-in documented by Group 6.
                # Real service authentication is still to be agreed.
                "X-User-Role": "SOURCING_MANAGER"
            }
        )

    def get_catalogue(self):
        response = self.client.get("/api/catalogue")
        response.raise_for_status()
        return response.json()

    def get_seniority_levels(self):
        response = self.client.get("/api/seniority-levels")
        response.raise_for_status()
        return response.json()

    def get_suppliers(self, selectable=True):
        response = self.client.get(
            "/api/suppliers",
            params={"selectable": str(selectable).lower()}
        )
        response.raise_for_status()
        return response.json()

    def get_framework_contracts(self, supplier_id=None):
        params = {}
        if supplier_id:
            params["supplier_id"] = supplier_id

        response = self.client.get(
            "/api/framework-contracts",
            params=params
        )
        response.raise_for_status()
        return response.json()

    def get_contract_versions(self, contract_id):
        response = self.client.get(
            f"/api/framework-contracts/{contract_id}/versions"
        )
        response.raise_for_status()
        return response.json()

    def get_contract_rates(self, version_id):
        response = self.client.get(
            f"/api/contract-versions/{version_id}/rates"
        )
        response.raise_for_status()
        return response.json()

    def close(self):
        self.client.close()

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc_value, traceback):
        self.close()
