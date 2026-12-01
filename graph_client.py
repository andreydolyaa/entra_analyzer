import os
import json
import requests
from pprint import pprint
from dotenv import load_dotenv
from errors import AuthError, GraphError

load_dotenv()


class GraphClient:
    MSFT_AUTH_URL = "https://login.microsoftonline.com"
    GRAPH_BASE_URL = "https://graph.microsoft.com"
    AZURE_TENANT_ID = os.getenv("AZURE_TENANT_ID")
    AZURE_CLIENT_ID = os.getenv("AZURE_CLIENT_ID")
    AZURE_CLIENT_SECRET = os.getenv("AZURE_CLIENT_SECRET")

    def __init__(self, base_url: str = f"{GRAPH_BASE_URL}/v1.0") -> None:
        self.base_url = base_url
        self.token = None

    def build_token_request(self) -> dict[str, dict[str, str | None] | str]:
        url = f"{self.MSFT_AUTH_URL}/{self.AZURE_TENANT_ID}/oauth2/v2.0/token"
        data = {
            "client_id": self.AZURE_CLIENT_ID,
            "scope": f"{self.GRAPH_BASE_URL}/.default",
            "client_secret": self.AZURE_CLIENT_SECRET,
            "grant_type": "client_credentials",
        }
        return {"body": data, "url": url}

    def get_access_token(self) -> str:
        token_request = self.build_token_request()

        try:
            response = requests.post(
                url=token_request["url"], data=token_request["body"], timeout=30
            )
        except requests.RequestException as e:
            raise AuthError(f"Token Request Failed: {e}") from e

        if not response.ok:
            data = response.json()
            raise AuthError(
                f"status_code: {data.get("status_code", "N/A")}\n"
                f"error: {data.get("error", "N/A")}\n"
                f"error_description: {data.get("error_description", "N/A")}\n"
            )

        self.token = response.json().get("access_token")
        if not self.token:
            raise AuthError("Auth token is empty")

        return self.token

    def _get(self, path: str, params: dict[str, str] | None = None) -> dict[str, any]:
        try:
            response = requests.get(
                f"{self.base_url}{path}",
                headers={"Authorization": f"Bearer {self.token}"},
                params=params,
                timeout=30,
            )

        except requests.RequestException as e:
            raise GraphError(f"GET [{path}] failed: {e}") from e

        if not response.ok:
            raise GraphError(f"GET {path} -> {response.status_code} {response.text}")

        return response.json()

    def get_all_users(self) -> list[dict[str, any]]:
        return self._get("/users")["value"]

    def get_user(self, upn: str):
        return self._get(f"/users/{upn}")

    def get_user_signings(self, user_id): 
        return self._get(f"/auditLogs/signIns/{user_id}")

    def get_directory_audits(self):
        return self._get(f"/auditLogs/directoryaudits")