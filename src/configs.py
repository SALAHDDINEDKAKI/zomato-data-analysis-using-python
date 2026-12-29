from pathlib import Path


PATH = Path(__file__).resolve().parent.parent

DATA_PATH = PATH / "data" / "raw" / "Zomato-data.csv"
CLEANED_DATA_PATH = PATH / "data" / "cleaned" / "Zomato-data-cleaned.csv"

IMAGES_DIR = PATH / "reports" / "images"