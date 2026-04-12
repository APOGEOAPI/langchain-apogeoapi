import requests
from typing import Any, Optional

BASE_URL = "https://api.apogeoapi.com/v1"


class ApogeoAPIClient:
    def __init__(self, api_key: str):
        if not api_key:
            raise ValueError("api_key is required")
        self.api_key = api_key
        self.session = requests.Session()
        self.session.headers.update({
            "X-API-Key": api_key,
            "Accept": "application/json",
            "User-Agent": "langchain-apogeoapi/1.0.0",
        })

    def get(self, path: str, params: Optional[dict] = None) -> Any:
        url = f"{BASE_URL}/{path.lstrip('/')}"
        resp = self.session.get(url, params={k: v for k, v in (params or {}).items() if v is not None})
        resp.raise_for_status()
        return resp.json()

    def get_country(self, code: str) -> dict:
        return self.get(f"countries/{code}")

    def list_countries(self, region: Optional[str] = None, limit: Optional[int] = None) -> list:
        return self.get("countries", {"region": region, "limit": limit})

    def search_countries(self, query: str) -> list:
        return self.get("countries/search", {"q": query})

    def get_states(self, country_code: str) -> list:
        return self.get(f"countries/{country_code}/states")

    def get_cities(self, country_code: str, state: Optional[str] = None, limit: Optional[int] = None) -> list:
        return self.get(f"countries/{country_code}/cities", {"state": state, "limit": limit})

    def geolocate_ip(self, ip: str) -> dict:
        return self.get(f"geolocate/{ip}")

    def get_currency_rate(self, currency_code: str) -> dict:
        return self.get(f"exchange-rates/{currency_code.upper()}")

    def global_search(self, query: str) -> dict:
        return self.get("search", {"q": query})
