import logging

def process_data(launch):
    logging.info(f"Processing launch data: {launch}")

    processed = {
        "name": launch.get("name"),
        "date_utc": launch.get("date_utc"),
        "success": launch.get("success"),
        "flight_number": launch.get("flight_number"),
        "details": launch.get("details")
    }

    logging.info(f"Processed launch data successfully")

    return  processed