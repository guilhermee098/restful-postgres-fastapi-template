from pydantic_settings import BaseSettings
from dotenv import load_dotenv
import os

load_dotenv()

class Settings(BaseSettings):
    postgres_connection_string: str = os.getenv("POSTGRES_CONNECTION_STRING")