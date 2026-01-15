import argparse
import logging
from src.api_client import fetch_api_data, load_config
from src.utils import save_to_json
from src.processor import process_data


# Set up logging
def setup_logging(log_file,log_level):
    logging.basicConfig(
        filename=log_file,
        level=getattr(logging,log_level),
        format='%(asctime)s - %(levelname)s - %(message)s'

    )

# Parsing the arguments
def parse_args():
    parser = argparse.ArgumentParser(description='Process SpaceX API data')
    parser.add_argument('--output', required=False, help='Specify custom output file')
    return parser.parse_args()


# Main function

def main():
    config= load_config()
    setup_logging(config["log_files"],config["log_level"])

    logging.info("Starting the program...")
    args= parse_args()
    output_file= args.output if args.output else config["output_files"]
    launch_data= fetch_api_data()
    if not launch_data:
        logging.error("Failed to fetch data from Spacex API. Exiting...")
        return

    processed_data= process_data(launch_data)
    save_to_json(processed_data, output_file)

    print("\n SapceX latest launch data fetched successfully and saved to output file.")
    print(f"Output file: {output_file}")
    print("Check the logs for more details.")
    logging.info("Program completed successfully.")


if __name__ == "__main__":
        main()
