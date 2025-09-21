import requests
import json

class HttpClient:
    def __init__(self, base_url, auth_header=None, custom_auth_header_key=None, custom_auth_header_value=None):
        self.base_url = base_url
        self.auth_header = auth_header
        self.custom_auth_header_key = custom_auth_header_key
        self.custom_auth_header_value = custom_auth_header_value
        self.headers = {"Content-Type": "application/json"}

        if self.auth_header:
            self.headers["Authorization"] = self.auth_header

        if self.custom_auth_header_key and self.custom_auth_header_value:
            self.headers[self.custom_auth_header_key] = self.custom_auth_header_value

    def get(self, endpoint, params=None):
        url = f"{self.base_url}{endpoint}"
        response = requests.get(url, params=params, headers=self.headers)
        return self._handle_response(response)

    def post(self, endpoint, data):
        url = f"{self.base_url}{endpoint}"
        response = requests.post(url, json=data, headers=self.headers)
        return self._handle_response(response)

    def put(self, endpoint, data):
        url = f"{self.base_url}{endpoint}"
        response = requests.put(url, json=data, headers=self.headers)
        return self._handle_response(response)

    def delete(self, endpoint):
        url = f"{self.base_url}{endpoint}"
        response = requests.delete(url, headers=self.headers)
        return self._handle_response(response)

    def _handle_response(self, response):
        try:
            response.raise_for_status()
            return response.json()
        except requests.exceptions.HTTPError as errh:
            return {"error": f"HTTP Error: {errh}"}
        except requests.exceptions.ConnectionError as errc:
            return {"error": f"Error Connecting: {errc}"}
        except requests.exceptions.Timeout as errt:
            return {"error": f"Timeout Error: {errt}"}
        except requests.exceptions.RequestException as err:
            return {"error": f"Something went wrong: {err}"}
        except json.JSONDecodeError:
            return {"error": "Invalid JSON response"}
