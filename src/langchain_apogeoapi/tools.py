"""LangChain tools for ApogeoAPI."""
import json
from typing import Optional, Type

from langchain_core.tools import BaseTool
from pydantic import BaseModel, Field

from .client import ApogeoAPIClient


# ---------------------------------------------------------------------------
# Input schemas
# ---------------------------------------------------------------------------

class CountryCodeInput(BaseModel):
    country_code: str = Field(description="ISO2 or ISO3 country code (e.g. 'US', 'USA', 'DE')")


class RegionInput(BaseModel):
    region: str = Field(default="", description="Region filter: Africa, Americas, Asia, Europe, Oceania (leave empty for all)")


class QueryInput(BaseModel):
    query: str = Field(description="Search query string")


class StatesInput(BaseModel):
    country_code: str = Field(description="ISO2 country code (e.g. 'US', 'DE', 'AR')")


class CitiesInput(BaseModel):
    country_code: str = Field(description="ISO2 country code (e.g. 'US', 'DE', 'AR')")
    state: str = Field(default="", description="State/province name filter (optional)")
    limit: int = Field(default=50, description="Maximum number of cities to return (default 50)")


class CurrencyInput(BaseModel):
    currency_code: str = Field(description="ISO 4217 currency code (e.g. 'EUR', 'JPY', 'BRL')")


class IPInput(BaseModel):
    ip: str = Field(description="IPv4 or IPv6 address to geolocate (e.g. '8.8.8.8')")


class GlobalSearchInput(BaseModel):
    query: str = Field(description="Search query to match countries, cities, or currencies")


# ---------------------------------------------------------------------------
# Tool implementations
# ---------------------------------------------------------------------------

class GetCountryTool(BaseTool):
    """Get detailed information about a country by ISO2 or ISO3 code."""

    name: str = "apogeoapi_get_country"
    description: str = (
        "Get detailed info about a country by ISO2 or ISO3 code. "
        "Returns name, capital, region, population, area, currency, languages, timezones, flag, and more. "
        "Example: country_code='US' or country_code='USA'."
    )
    args_schema: Type[BaseModel] = CountryCodeInput
    api_key: str

    def _run(self, country_code: str) -> str:
        client = ApogeoAPIClient(self.api_key)
        result = client.get_country(country_code)
        return json.dumps(result, ensure_ascii=False)

    async def _arun(self, country_code: str) -> str:
        return self._run(country_code)


class ListCountriesTool(BaseTool):
    """List all countries, optionally filtered by region."""

    name: str = "apogeoapi_list_countries"
    description: str = (
        "List all countries, optionally filtered by region. "
        "Valid regions: Africa, Americas, Asia, Europe, Oceania. "
        "Leave region empty to retrieve all countries. "
        "Returns a list with name, ISO codes, capital, region, and flag for each country."
    )
    args_schema: Type[BaseModel] = RegionInput
    api_key: str

    def _run(self, region: str = "") -> str:
        client = ApogeoAPIClient(self.api_key)
        result = client.list_countries(region=region or None)
        return json.dumps(result, ensure_ascii=False)

    async def _arun(self, region: str = "") -> str:
        return self._run(region)


class SearchCountriesTool(BaseTool):
    """Search countries by name."""

    name: str = "apogeoapi_search_countries"
    description: str = (
        "Search countries by name. Useful when you have a partial or full country name "
        "and need to find the matching country data including ISO codes and region. "
        "Example: query='germany' or query='united'."
    )
    args_schema: Type[BaseModel] = QueryInput
    api_key: str

    def _run(self, query: str) -> str:
        client = ApogeoAPIClient(self.api_key)
        result = client.search_countries(query)
        return json.dumps(result, ensure_ascii=False)

    async def _arun(self, query: str) -> str:
        return self._run(query)


class GetStatesTool(BaseTool):
    """Get states/provinces for a country."""

    name: str = "apogeoapi_get_states"
    description: str = (
        "Get states, provinces, or administrative divisions for a country by ISO2 code. "
        "Returns a list of states with name, code, and type. "
        "Example: country_code='US' returns all 50 US states."
    )
    args_schema: Type[BaseModel] = StatesInput
    api_key: str

    def _run(self, country_code: str) -> str:
        client = ApogeoAPIClient(self.api_key)
        result = client.get_states(country_code)
        return json.dumps(result, ensure_ascii=False)

    async def _arun(self, country_code: str) -> str:
        return self._run(country_code)


class GetCitiesTool(BaseTool):
    """Get cities for a country, optionally filtered by state."""

    name: str = "apogeoapi_get_cities"
    description: str = (
        "Get cities for a country by ISO2 code, optionally filtered by state/province name. "
        "Returns city names with coordinates and population data. "
        "Example: country_code='US', state='California', limit=20."
    )
    args_schema: Type[BaseModel] = CitiesInput
    api_key: str

    def _run(self, country_code: str, state: str = "", limit: int = 50) -> str:
        client = ApogeoAPIClient(self.api_key)
        result = client.get_cities(
            country_code,
            state=state or None,
            limit=limit,
        )
        return json.dumps(result, ensure_ascii=False)

    async def _arun(self, country_code: str, state: str = "", limit: int = 50) -> str:
        return self._run(country_code, state, limit)


class GetCurrencyRateTool(BaseTool):
    """Get the USD exchange rate for a currency."""

    name: str = "apogeoapi_get_currency_rate"
    description: str = (
        "Get the current USD exchange rate for a given currency code (ISO 4217). "
        "Returns the rate against USD, currency name, symbol, and last updated timestamp. "
        "Examples: currency_code='EUR', 'JPY', 'BRL', 'GBP', 'ARS'."
    )
    args_schema: Type[BaseModel] = CurrencyInput
    api_key: str

    def _run(self, currency_code: str) -> str:
        client = ApogeoAPIClient(self.api_key)
        result = client.get_currency_rate(currency_code)
        return json.dumps(result, ensure_ascii=False)

    async def _arun(self, currency_code: str) -> str:
        return self._run(currency_code)


class GeolocateIPTool(BaseTool):
    """Geolocate an IP address."""

    name: str = "apogeoapi_geolocate_ip"
    description: str = (
        "Geolocate an IP address — returns country, city, region, timezone, ISP, ASN, "
        "latitude, longitude, and whether the IP is a VPN/proxy/Tor exit node. "
        "Supports both IPv4 and IPv6. Example: ip='8.8.8.8'."
    )
    args_schema: Type[BaseModel] = IPInput
    api_key: str

    def _run(self, ip: str) -> str:
        client = ApogeoAPIClient(self.api_key)
        result = client.geolocate_ip(ip)
        return json.dumps(result, ensure_ascii=False)

    async def _arun(self, ip: str) -> str:
        return self._run(ip)


class GlobalSearchTool(BaseTool):
    """Search across countries, cities, and currencies at once."""

    name: str = "apogeoapi_global_search"
    description: str = (
        "Search across countries, cities, and currencies at once with a single query. "
        "Useful when you don't know whether a term refers to a country, city, or currency. "
        "Returns categorized results from all data types. Example: query='Paris' or query='EUR'."
    )
    args_schema: Type[BaseModel] = GlobalSearchInput
    api_key: str

    def _run(self, query: str) -> str:
        client = ApogeoAPIClient(self.api_key)
        result = client.global_search(query)
        return json.dumps(result, ensure_ascii=False)

    async def _arun(self, query: str) -> str:
        return self._run(query)
