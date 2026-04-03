"""JSON storage functions for the gradebook application."""

import json
import logging
import os

DEFAULT_PATH = "data/gradebook.json"

logger = logging.getLogger(__name__)


def load_data(path=DEFAULT_PATH):
    """Load gradebook data from a JSON file."""
    try:
        with open(path, "r", encoding="utf-8") as file:
            data = json.load(file)
            logger.info("Loaded data from %s", path)
            return data
    except FileNotFoundError:
        logger.info("Data file not found. Starting with empty data.")
        return {"students": [], "courses": [], "enrollments": []}
    except json.JSONDecodeError:
        logger.error("JSON file is corrupted or invalid: %s", path)
        print("Warning: JSON file is invalid. Starting with empty data.")
        return {"students": [], "courses": [], "enrollments": []}
    except Exception as error:
        logger.error("Unexpected error while loading data: %s", error)
        print("An unexpected error happened while loading data.")
        return {"students": [], "courses": [], "enrollments": []}


def save_data(data, path=DEFAULT_PATH):
    """Save gradebook data to a JSON file."""
    try:
        folder = os.path.dirname(path)
        if folder:
            os.makedirs(folder, exist_ok=True)

        with open(path, "w", encoding="utf-8") as file:
            json.dump(data, file, indent=4)
            logger.info("Saved data to %s", path)
    except Exception as error:
        logger.error("Failed to save data: %s", error)
        raise