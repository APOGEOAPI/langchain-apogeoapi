"""ApogeoAPI toolkit for LangChain agents."""
from typing import List

from langchain_core.tools import BaseTool
from pydantic import BaseModel

from .tools import (
    GetCountryTool,
    ListCountriesTool,
    SearchCountriesTool,
    GetStatesTool,
    GetCitiesTool,
    GetCurrencyRateTool,
    GeolocateIPTool,
    GlobalSearchTool,
)


class ApogeoAPIToolkit(BaseModel):
    """Toolkit providing all 8 ApogeoAPI tools for LangChain agents.

    Instantiate with your API key and call ``get_tools()`` to retrieve
    the list of tools ready to be passed to a LangChain agent.

    Example::

        from langchain_apogeoapi import ApogeoAPIToolkit

        toolkit = ApogeoAPIToolkit(api_key="your-api-key")
        tools = toolkit.get_tools()
    """

    api_key: str

    def get_tools(self) -> List[BaseTool]:
        """Return all 8 ApogeoAPI LangChain tools initialized with this API key."""
        return [
            GetCountryTool(api_key=self.api_key),
            ListCountriesTool(api_key=self.api_key),
            SearchCountriesTool(api_key=self.api_key),
            GetStatesTool(api_key=self.api_key),
            GetCitiesTool(api_key=self.api_key),
            GetCurrencyRateTool(api_key=self.api_key),
            GeolocateIPTool(api_key=self.api_key),
            GlobalSearchTool(api_key=self.api_key),
        ]
