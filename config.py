import os
from dotenv import load_dotenv

load_dotenv()

APP_NAME = "LearnMind AI"
APP_VERSION = "1.0.0"

HF_TOKEN = os.getenv("HF_TOKEN")

MODEL_NAME = os.getenv(
    "MODEL_NAME",
    "Qwen/Qwen2.5-7B-Instruct"
)

DATABASE_NAME = os.getenv(
    "DATABASE_NAME",
    "learnmind.db"
)

MAX_TOKENS = 500
REQUEST_TIMEOUT = 90
