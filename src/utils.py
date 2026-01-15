import json
import logging

def save_to_json(data, filename):
    try:
        with open(filename,'w') as f:
            json.dump(data,f, indent=4)
            logging.info(f"Data saved to {filename}")
            
    except Exception as e:
        logging.error(f"Error saving data to {filename}: {e}")
    