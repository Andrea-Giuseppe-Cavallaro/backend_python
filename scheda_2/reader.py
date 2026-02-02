from requests import get
from requests.exceptions import Timeout, ConnectionError, HTTPError

class Reader:
    URL = "https://pokeapi.co/api/v2/pokemon/"
    __instance = None

    # Rendo la classe reader un singleton
    def __new__(cls):
        if cls.__instance is None:
            cls.__instance = super().__new__(cls)
        return cls.__instance
    
    # Metodo per la richiesta HTTP
    def __http_request(self, path_variables: str) -> dict:
        try:
            response = get(self.URL + path_variables, timeout=5)
            response.raise_for_status()
            return response.json()
        except Timeout:
            return {"error": "Request timed out"}
        except ConnectionError:
            return {"error": "Connection error"}
        except HTTPError as e:
            return {"error": "HTTP error",
                    "status code": e.response.status_code}

    # Metodo per ottenere i dati della creatura
    def get_data(self, path_variables: str) -> dict:
        if(not path_variables):
            return {"error": "No path variables provided"}
        data = self.__http_request(path_variables)
        if "error" in data:
            return {"error": data["error"], "status code": data.get("status code")}
        
        return {
            'id': data["id"],
            'name': data["name"],
            'height': data["height"],
            'weight': data["weight"],
            'types': [t['type']['name'] for t in data.get('types', [])],
            'stats': {s['stat']['name']: s['base_stat'] for s in data.get('stats', [])}
        }