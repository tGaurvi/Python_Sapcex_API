import requests
import logging
import yaml

def load_config():
    with open("src/config.yaml", "r") as f:
        return yaml.safe_load(f)
     
config = load_config()

# Fetch API data
def fetch_api_data():
    
    api_url = config["api_url"]
    timeout = config["timeout"]
    try:
        logging.info(f"Calling Spacex api: {api_url}")
        response= requests.get(url=api_url, timeout=timeout)
        response.raise_for_status()
        logging.info(f"Response received: {response.status_code}")  
        return response.json()
    
    except requests.exceptions.RequestException as e:
        logging.error(f"Error fetching data from Spacex API: {e}")
        return None

# print(fetch_api_data())